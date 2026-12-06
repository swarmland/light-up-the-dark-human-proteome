"""Check the canonical CCDC66 sequence, annotation intervals and cited studies."""
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "A2RUB6" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 4
header, *lines = (root / "canonical.fa").read_text().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_001135419.1" and sequence == identity["sequence"]["value"]
assert len(sequence) == 948 and sequence[57] == "Q"
model, = [m for m in read("model") if m["entryId"] == "AF-A2RUB6-F1"]
assert model["sequence"] == sequence and model["latestVersion"] == 6
assert (model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (1, 948, 56.81)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in read("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "A2RUB6"
    for location in protein["entry_protein_locations"] for fragment in location["fragments"]
}
assert {("IPR040467", 412, 563), ("IPR039183", 35, 947)} <= intervals
atlas = read("atlas")
assert (atlas["Gene"], atlas["Ensembl"], atlas["RNA tissue specificity"]) == (
    "CCDC66", "ENSG00000180376", "Low tissue specificity")
edge, = [e for e in read("partners") if e["preferredName_B"] == "CCDC14"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000378167", 9606, 0.902, 0.801)
papers = {
    article.findtext("MedlineCitation/PMID"): " ".join(
        "".join(section.itertext()) for section in article.findall(".//AbstractText"))
    for article in ET.parse(root / "studies.xml").findall("PubmedArticle")
}
assert "excluded the CCDC66 variant" in papers["28369829"] and "p.Asn167Ser" in papers["28369829"]
assert "p.Q58X" in papers["37852749"] and "200 sporadic" in papers["37852749"]
assert "Schapendoes" in papers["19777273"] and "inner segments" in papers["19777273"]
print("Verified canonical CCDC66, structure prediction, domains, RNA, network edge and three primary abstracts.")
