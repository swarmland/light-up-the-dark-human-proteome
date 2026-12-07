"""Verify human CLRN2 sequence coordinates and primary source identifiers."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "A0PK11" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().splitlines()
seq = "".join(lines)
assert header.split()[0] == ">NP_001073296.1" and seq == identity["sequence"]["value"]
assert len(seq) == 232 and seq[164] == "T"
model, = record("model")
assert model["entryId"] == "AF-A0PK11-F1" and model["sequence"] == seq
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 232, 91.31)
intervals = {
    (entry["metadata"]["accession"], f["start"], f["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "A0PK11"
    for location in protein["entry_protein_locations"] for f in location["fragments"]
}
assert {("IPR026748", 1, 232)} <= intervals
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CLRN2", "ENSG00000249581")
assert atlas["RNA tissue specificity"] == "Not detected"
assert atlas["RNA tissue specific nTPM"] is None
edge, = [e for e in record("partners") if e["preferredName_B"] == "CACNG2"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000424711", 9606, 0.728, 0, 0.728)
studies = record("studies")["result"]
for pmid, doi in [("33496845", "10.1007/s00439-020-02254-z"), ("31448880", "10.15252/emmm.201910288")]:
    assert doi in {i["value"] for i in studies[pmid]["articleids"] if i["idtype"] == "doi"}
print("Verified CLRN2 sequence, Thr165, model, family boundaries, RNA, association scores and two primary citations.")
