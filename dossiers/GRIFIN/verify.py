"""Compare saved or refreshed GRIFIN records with the claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "A4D1Z8" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 116
assert identity["entryAudit"]["sequenceVersion"] == 4
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_001381716.1"
sequence = identity["sequence"]["value"]
assert len(sequence) == 144 and sequence == "".join(chain)
tissue = next(comment for comment in identity["comments"] if comment["commentType"] == "TISSUE SPECIFICITY")
assert any(e.get("id") == "18087242" for item in tissue["texts"] for e in item["evidences"])

model = record("model")[0]
assert (model["entryId"], model["latestVersion"]) == ("AF-A4D1Z8-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (1, 144, 87.0)
domain = next(d for d in record("domains")["results"] if d["metadata"]["accession"] == "IPR001079")
assert any(
    (fragment["start"], fragment["end"]) == (3, 133)
    for protein in domain["proteins"] if protein["accession"].upper() == "A4D1Z8"
    for location in protein["entry_protein_locations"] for fragment in location["fragments"]
)

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("GRIFIN", "ENSG00000275572")
assert atlas["RNA tissue specificity"] == "Not detected"
assert atlas["RNA tissue specific nTPM"] is None
edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "CRYBA4")
assert (edge["stringId_A"], edge["ncbiTaxonId"]) == ("9606.ENSP00000481185", 9606)
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.607, 0.592, 0)
print("Verified GRIFIN sequence, tissue citation, model, domain, expression and network evidence")
