"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q7RTW8"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 172
assert identity["entryAudit"]["sequenceVersion"] == 1
chains = {}
for entry in (root / "sequences.fa").read_text().strip().split(">")[1:]:
    header, *lines = entry.splitlines()
    chains[header.split()[0]] = "".join(lines)
sequence = identity["sequence"]["value"]
assert len(sequence) == 1153 and chains["DAA00022.1"] == sequence
feature = next(f for f in identity["features"] if f.get("featureId") == "VSP_043347")
assert (feature["location"]["start"]["value"], feature["location"]["end"]["value"]) == (328, 341)
assert chains["NP_653273.3"] == sequence[:327] + sequence[341:]
assert any(x["id"] == "NP_653273.3" and x.get("isoformId") == "Q7RTW8-5"
           for x in identity["uniProtKBCrossReferences"])
models = {m["entryId"]: m for m in record("model")}
for key, chain, confidence in (("AF-Q7RTW8-F1", sequence, 84.06),
                               ("AF-Q7RTW8-5-F1", chains["NP_653273.3"], 85.56)):
    model = models[key]
    assert model["sequence"] == chain and model["latestVersion"] == 6
    assert (model["uniprotStart"], model["uniprotEnd"]) == (1, len(chain))
    assert model["globalMetricValue"] == confidence

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q7RTW8"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR059515", 30, 153), ("IPR026664", 253, 1134)} <= matches

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("OTOA", "ENSG00000155719")
assert atlas["RNA tissue specificity"] == "Group enriched"
assert atlas["RNA tissue specific nTPM"] == {"lymphoid tissue": "1.9", "testis": "3.8"}

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "OTOG")
assert edge["stringId_A"] == "9606.ENSP00000496564" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.956, 0.956, 0)
print("OTOA sequence, model, domain intervals, expression and STRING channels verified")
