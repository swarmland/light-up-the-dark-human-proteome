"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q6UX39"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 146
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_997722.1"
sequence = identity["sequence"]["value"]
assert len(sequence) == 209 and sequence == "".join(chain)

model = next(m for m in record("model") if m["entryId"] == "AF-Q6UX39-F1")
assert (model["entryId"], model["latestVersion"]) == ("AF-Q6UX39-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 209)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 48.41

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q6UX39"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR031501", 1, 209) in matches

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("AMTN", "ENSG00000187689")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"lymphoid tissue": "26.5", "salivary gland": "6.2", "stomach 1": "6.9"}

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "ENAM")
assert edge["stringId_A"] == "9606.ENSP00000341013" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.987, 0.987, 0)
print("AMTN sequence, model, domain intervals, expression and STRING channels verified")
