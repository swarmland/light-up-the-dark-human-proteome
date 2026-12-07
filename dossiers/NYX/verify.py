"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q9GZU5"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 189
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_072089.2"
sequence = identity["sequence"]["value"]
assert len(sequence) == 476 and sequence == "".join(chain)

model = record("model")[0]
assert (model["entryId"], model["latestVersion"]) == ("AF-Q9GZU5-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 476)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 81.88

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9GZU5"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR000483", 331, 382) in matches
repeat_bounds = sorted((start, end) for accession, start, end in matches if accession == "IPR003591")
assert len(repeat_bounds) == 9 and repeat_bounds[0] == (80, 103) and repeat_bounds[-1] == (296, 319)

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("NYX", "ENSG00000188937")
assert atlas["RNA tissue specificity"] == "Not detected"
assert atlas["RNA tissue specific nTPM"] is None

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "TRPM1")
assert edge["stringId_A"] == "9606.ENSP00000340328" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.956, 0.956, 0)
print("NYX sequence, model, domain intervals, expression and STRING channels verified")
