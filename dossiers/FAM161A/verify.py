"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q3B820"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 148
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_115556.2"
sequence = identity["sequence"]["value"]
assert len(sequence) == 660 and sequence == "".join(chain)

model = next(item for item in record("model") if item["entryId"] == "AF-Q3B820-F1")
assert (model["entryId"], model["latestVersion"]) == ("AF-Q3B820-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 660)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 66.38 and model["fractionPlddtVeryLow"] == 0.297

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q3B820"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR019579", 235, 576) in matches

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("FAM161A", "ENSG00000170264")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"] == {"retina": "26.9"}

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "CCT2")
assert edge["stringId_A"] == "9606.ENSP00000385158" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["ascore"], edge["dscore"], edge["escore"]) == (0.937, 0.823, 0.615, 0)
studies = record("studies")["result"]
expected_dois = {
    "22791751": "10.1093/hmg/dds268",
    "22940612": "10.1093/hmg/dds368",
    "35709082": "10.1371/journal.pbio.3001649",
}
for pmid, doi in expected_dois.items():
    identifiers = {item["idtype"]: item["value"] for item in studies[pmid]["articleids"]}
    assert identifiers["doi"] == doi

print("FAM161A sequence, model, domains, expression, STRING channels and citations verified")
