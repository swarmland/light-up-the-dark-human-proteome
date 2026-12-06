"""Check reported isoform mappings and database observations."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


sequences = {}
for record in (root / "refseq.fa").read_text().split(">")[1:]:
    header, *lines = record.splitlines()
    sequences[header.split()[0]] = "".join(lines)

identity = read("identity")
assert identity["primaryAccession"] == "Q17RF5"
assert identity["entryAudit"]["sequenceVersion"] == 1
assert identity["sequence"]["value"] == sequences["NP_848592.2"]
refs = {r["id"]: r for r in identity["uniProtKBCrossReferences"] if r["database"] == "RefSeq"}
models = {m["entryId"]: m for m in read("model")}
for protein, transcript, isoform, model_id, size, confidence in (
    ("NP_848592.2", "NM_178497.5", "Q17RF5-1", "AF-Q17RF5-F1", 130, 61.72),
    ("NP_001193910.1", "NM_001206981.2", "Q17RF5-2", "AF-Q17RF5-2-F1", 176, 45.94),
):
    assert refs[protein]["properties"][0]["value"] == transcript
    assert refs[protein]["isoformId"] == isoform
    assert len(sequences[protein]) == size
    model = models[model_id]
    assert model["sequence"] == sequences[protein]
    assert (model["latestVersion"], model["globalMetricValue"]) == (6, confidence)
third = refs["NP_001244001.1"]
assert len(sequences[third["id"]]) == 85 and "isoformId" not in third
assert third["properties"][0]["value"] == "NM_001257072.2"
family, = read("domains")["results"]
assert (family["metadata"]["accession"], family["metadata"]["type"]) == ("IPR031706", "family")
region, = family["proteins"][0]["entry_protein_locations"][0]["fragments"]
assert (region["start"], region["end"]) == (1, 130)
assert read("atlas")["RNA tissue specific nTPM"]["placenta"] == "5.5"
edge, = [row for row in read("partners") if row["preferredName_B"] == "WDR72"]
assert edge["score"] == edge["tscore"] == 0.778 and edge["escore"] == 0
print("Verified three RefSeq mappings, two model sequences and confidence values, family, RNA and network records.")

study = read("study")["result"]["42397436"]
ids = {i["idtype"]: i["value"] for i in study["articleids"]}
assert ids["doi"] == "10.1007/s00223-026-01562-2" and ids["pmc"] == "PMC13331816"
print("Verified the ODAPH human pedigree and staged mouse microscopy citation.")
