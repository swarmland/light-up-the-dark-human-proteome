"""Check dossier values against a directory of downloaded source responses."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
model, = record("model")
sequence = identity["sequence"]["value"]
refseq = (root / "refseq.fa").read_text().splitlines()
assert "NP_853647.1" in refseq[0]
assert identity["primaryAccession"] == "Q3LI61"
assert identity["entryAudit"]["sequenceVersion"] == 1
assert len(sequence) == 65 and sequence == model["sequence"] == "".join(refseq[1:])
assert (model["entryId"], model["latestVersion"], model["globalMetricValue"]) == (
    "AF-Q3LI61-F1", 6, 44.78
)

matches = set()
for entry in record("domains")["results"]:
    metadata = entry["metadata"]
    for location in entry["proteins"][0]["entry_protein_locations"]:
        for fragment in location["fragments"]:
            matches.add((metadata["accession"], metadata["type"], fragment["start"], fragment["end"]))
assert matches == {("IPR021743", "family", 1, 59), ("IPR052878", "family", 27, 65)}

atlas = record("atlas")
assert atlas["Ensembl"] == "ENSG00000184032"
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"]["skin 1"] == "1.6"
partners = record("partners")
assert len(partners) == 10 and all(row["escore"] == 0 for row in partners)
top = max(partners, key=lambda row: row["score"])
assert (top["preferredName_B"], top["score"]) == ("KRTAP7-1", 0.958)
print("Verified sequence identity, model confidence, family boundaries, skin RNA and association scores.")
