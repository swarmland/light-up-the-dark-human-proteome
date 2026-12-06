"""Check the numerical and identity claims against downloaded source records."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "Q5T750"
assert identity["entryAudit"]["sequenceVersion"] == 1
model, = read("model")
fasta = (root / "refseq.fa").read_text().splitlines()
assert "NP_001019850.1" in fasta[0]
assert len(model["sequence"]) == 250
assert model["sequence"] == identity["sequence"]["value"] == "".join(fasta[1:])
assert (model["entryId"], model["latestVersion"]) == ("AF-Q5T750-F1", 6)
assert (model["globalMetricValue"], model["fractionPlddtVeryLow"]) == (44.94, 0.684)
family, = read("families")["results"]
assert (family["metadata"]["accession"], family["metadata"]["type"]) == ("IPR053348", "family")
region, = family["proteins"][0]["entry_protein_locations"][0]["fragments"]
assert (region["start"], region["end"]) == (32, 156)
assert read("atlas")["RNA tissue specific nTPM"]["skin 1"] == "639.5"
edge, = [row for row in read("partners") if row["preferredName_B"] == "KPRP"]
assert [edge[k] for k in ("score", "escore", "ascore", "tscore")] == [0.925, 0.453, 0.738, 0.522]
print("Verified canonical sequence and structure, family, expression and interaction records.")
