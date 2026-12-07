"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "O60938"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 209
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_008966.1"
sequence = identity["sequence"]["value"]
assert len(sequence) == 352 and sequence == "".join(chain)

model = next(m for m in record("model") if m["entryId"] == "AF-O60938-F1")
assert (model["entryId"], model["latestVersion"]) == ("AF-O60938-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 352)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 87.56

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "O60938"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000372", 41, 75), ("IPR050333", 32, 350)} <= matches
assert sum(accession == "IPR003591" for accession, _, _ in matches) == 6

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("KERA", "ENSG00000139330")
assert atlas["RNA tissue specificity"] == "Not detected"
assert atlas["RNA tissue specific nTPM"] is None

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "BLMH")
assert edge["stringId_A"] == "9606.ENSP00000266719" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.977, 0, 0.977)
print("KERA sequence, model, domain intervals, expression and STRING channels verified")
