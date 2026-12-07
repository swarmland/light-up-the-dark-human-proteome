"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q2WEN9"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 149
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_001034302.2"
sequence = identity["sequence"]["value"]
assert len(sequence) == 425 and sequence == "".join(chain)

model = next(m for m in record("model") if m["entryId"] == "AF-Q2WEN9-F1")
assert (model["entryId"], model["latestVersion"]) == ("AF-Q2WEN9-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 425)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 90.25

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q2WEN9"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR013106", 32, 126), ("IPR013106", 323, 421),
        ("IPR003598", 144, 208), ("IPR003598", 243, 300)} <= matches

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CEACAM16", "ENSG00000213892")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"pancreas": "1.9"}

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "TECTA")
assert edge["stringId_A"] == "9606.ENSP00000466561" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.715, 0.704, 0.046)
variant = next(feature for feature in identity["features"] if feature.get("featureId") == "VAR_067769")
assert tuple(variant["location"][key]["value"] for key in ("start", "end")) == (140, 140)
assert variant["alternativeSequence"] == {"originalSequence": "T", "alternativeSequences": ["P"]}
assert sequence[139] == "T"
print("CEACAM16 sequence, model, domain intervals, expression and STRING channels verified")
