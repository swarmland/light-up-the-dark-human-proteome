"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q9BYD5"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 141
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_115877.2"
sequence = identity["sequence"]["value"]
assert len(sequence) == 112 and sequence == "".join(chain)

model = record("model")[0]
assert (model["entryId"], model["latestVersion"]) == ("AF-Q9BYD5-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 112)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 85.0

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9BYD5"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR006461", 20, 111) in matches

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CNFN", "ENSG00000105427")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"esophagus": "2986.1", "vagina": "1350.2", "cervix": "1123.8"}

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "LOR")
assert edge["stringId_A"] == "9606.ENSP00000222032" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.833, 0.801, 0)
print("CNFN sequence, model, domain intervals, expression and STRING channels verified")
