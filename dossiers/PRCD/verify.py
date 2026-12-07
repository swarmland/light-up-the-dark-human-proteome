"""Check the short human PRCD sequence and the measurements cited in the dossier."""

from pathlib import Path
import json
import sys

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "Q00LT1"
assert identity["entryAudit"]["sequenceVersion"] == 1
assert identity["entryAudit"]["entryVersion"] == 122
assert all(r["database"] != "PDB" for r in identity["uniProtKBCrossReferences"])
header, *lines = (root / "refseq.fa").read_text().splitlines()
assert "NP_001071088.1" in header
sequence = identity["sequence"]["value"]
assert len(sequence) == 54 and sequence == "".join(lines)
model, = read("model")
assert model["entryId"] == "AF-Q00LT1-F1" and model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 54, 63.97)
family, = read("domains")["results"]
assert (family["metadata"]["accession"], family["metadata"]["type"]) == ("IPR027937", "family")
fragment, = family["proteins"][0]["entry_protein_locations"][0]["fragments"]
assert (fragment["start"], fragment["end"]) == (1, 54)
atlas = read("atlas")
assert atlas["RNA tissue specificity"] == "Tissue enriched" and atlas["RNA tissue specific nTPM"]["retina"] == "44.6"
edge, = [row for row in read("partners") if row["preferredName_B"] == "PCARE"]
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.837, 0.836, 0)
print("Verified human PRCD sequence, structural coverage, family assignment, retinal RNA and network evidence.")
