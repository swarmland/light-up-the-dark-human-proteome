"""Check the canonical LCA5 sequence, annotation intervals and cited studies."""
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "Q86VQ0" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_859065.2" and sequence == identity["sequence"]["value"]
assert len(sequence) == 697
model, = [m for m in read("model") if m["entryId"] == "AF-Q86VQ0-F1"]
assert model["sequence"] == sequence and model["latestVersion"] == 6
assert (model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (1, 697, 63.22)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in read("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q86VQ0"
    for location in protein["entry_protein_locations"] for fragment in location["fragments"]
}
assert {("IPR028933", 100, 292), ("IPR026188", 1, 696)} <= intervals
atlas = read("atlas")
assert (atlas["Gene"], atlas["Ensembl"], atlas["RNA tissue specificity"]) == (
    "LCA5", "ENSG00000135338", "Low tissue specificity")
edge, = [e for e in read("partners") if e["preferredName_B"] == "OFD1"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000376686", 9606, 0.893, 0.456)
papers = {
    article.findtext("MedlineCitation/PMID"): " ".join(
        "".join(section.itertext()) for section in article.findall(".//AbstractText"))
    for article in ET.parse(root / "studies.xml").findall("PubmedArticle")
}
assert "five families" in papers["17546029"] and "sixth family" in papers["17546029"]
assert "HEK293T" in papers["21606596"] and "inactivation in mice" in papers["21606596"]
print("Verified LCA5 canonical chain, model, domains, expression, OFD1 edge and two primary studies.")
