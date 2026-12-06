"""Validate the dossier's accession mappings and quantitative database evidence."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "A0PK05"
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq = {}
for record in (root / "refseq.fa").read_text().split(">")[1:]:
    header, *lines = record.splitlines()
    refseq[header.split()[0]] = "".join(lines)
models = {model["entryId"]: model for model in read("model")}
refs = {ref["id"]: ref for ref in identity["uniProtKBCrossReferences"] if ref["database"] == "RefSeq"}
assert identity["sequence"]["value"] == refseq["NP_001116848.1"]
for accession, isoform, model_id, length, confidence in (
    ("NP_001116848.1", "A0PK05-1", "AF-A0PK05-F1", 275, 57.44),
    ("NP_001332855.1", "A0PK05-2", "AF-A0PK05-2-F1", 157, 63.94),
):
    assert refs[accession]["isoformId"] == isoform
    model = models[model_id]
    assert len(refseq[accession]) == length
    assert model["sequence"] == refseq[accession]
    assert (model["latestVersion"], model["globalMetricValue"]) == (6, confidence)

family, = read("domains")["results"]
assert (family["metadata"]["accession"], family["metadata"]["type"]) == ("IPR032055", "family")
region, = family["proteins"][0]["entry_protein_locations"][0]["fragments"]
assert (region["start"], region["end"]) == (1, 275)
assert read("atlas")["RNA tissue specific nTPM"] == {"kidney": "76.7", "choroid plexus": "45.3"}
edge, = [row for row in read("partners") if row["preferredName_B"] == "TMEM213"]
assert [edge[k] for k in ("score", "tscore", "ascore", "escore")] == [0.516, 0.499, 0.075, 0]
print("Verified isoform identities, sequence and model confidence, family interval, tissue RNA and association scores.")

study = read("study")["result"]["41308066"]
ids = {i["idtype"]: i["value"] for i in study["articleids"]}
assert ids["doi"] == "10.1159/000549598" and ids["pmc"] == "PMC12782617"
print("Verified identifiers for the clinical cohort and isoform proteomics study.")
