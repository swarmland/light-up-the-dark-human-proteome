"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q9BT76"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 169
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_085047.1"
sequence = identity["sequence"]["value"]
refseq = "".join(chain)
assert len(sequence) == len(refseq) == 320
assert [(i, a, b) for i, (a, b) in enumerate(zip(sequence, refseq), 1) if a != b] == [(319, "W", "R")]

variant = next(feature for feature in identity["features"] if feature.get("featureId") == "VAR_047805")
assert variant["type"] == "Natural variant"
assert tuple(variant["location"][key]["value"] for key in ("start", "end")) == (319, 319)
assert variant["alternativeSequence"] == {"originalSequence": "W", "alternativeSequences": ["R"]}
assert {"database": "dbSNP", "id": "rs1799126"} in variant["featureCrossReferences"]

models = {m["entryId"]: m for m in record("model")}
model = models["AF-Q9BT76-F1"]
alternative = models["AF-Q9BT76-3-F1"]
assert (alternative["uniprotEnd"], alternative["globalMetricValue"]) == (276, 81.06)
assert (model["entryId"], model["latestVersion"]) == ("AF-Q9BT76-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 320)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 52.72

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9BT76"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR024831", 1, 298) in matches

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("UPK3B", "ENSG00000243566")
assert atlas["RNA tissue specificity"] == "Group enriched"
assert atlas["RNA tissue specific nTPM"] == {
    "adipose tissue": "113.3", "esophagus": "64.1", "lung": "47.7", "urinary bladder": "34.1"
}

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "UPK1B")
assert edge["stringId_A"] == "9606.ENSP00000334938" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.956, 0.938, 0)
print("UPK3B sequence, model, domain intervals, expression and STRING channels verified")
