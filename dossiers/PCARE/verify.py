import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "A6NGG8" and identity["entryAudit"]["sequenceVersion"] == 1
assert identity["genes"][0]["geneName"]["value"] == "PCARE"
assert "C2orf71" in {s["value"] for s in identity["genes"][0]["synonyms"]}
fasta = (root / "refseq.fa").read_text().splitlines()
assert "NP_001025054.1" in fasta[0]
sequence = identity["sequence"]["value"]
assert len(sequence) == 1288 and sequence == "".join(fasta[1:])
model, = read("model")
assert model["entryId"] == "AF-A6NGG8-F1" and model["sequence"] == sequence
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 1288)
assert (model["globalMetricValue"], model["fractionPlddtVeryLow"]) == (43.78, 0.82)
family, = read("domains")["results"]
assert (family["metadata"]["accession"], family["metadata"]["type"]) == ("IPR029352", "family")
fragment, = family["proteins"][0]["entry_protein_locations"][0]["fragments"]
assert (fragment["start"], fragment["end"]) == (1, 1266)
assert read("atlas")["RNA tissue specific nTPM"]["retina"] == "26.4"
edge, = [r for r in read("partners") if r["preferredName_B"] == "IMPG2"]
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.84, 0.837, 0)
print("Verified PCARE identity, structure, family assignment, retinal RNA and network evidence.")
