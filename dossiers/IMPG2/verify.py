"""Verify human IMPG2 sequence coordinates and primary source identifiers."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q9BZV3" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 3
header, *lines = (root / "canonical.fa").read_text().splitlines()
seq = "".join(lines)
assert header.split()[0] == ">NP_057331.2" and seq == identity["sequence"]["value"]
assert len(seq) == 1241
model, = [m for m in record("model") if m["entryId"] == "AF-Q9BZV3-F1"]
assert model["entryId"] == "AF-Q9BZV3-F1" and model["sequence"] == seq
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 1241, 53.56)
intervals = {
    (entry["metadata"]["accession"], f["start"], f["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9BZV3"
    for location in protein["entry_protein_locations"] for f in location["fragments"]
}
assert {("IPR000082", 239, 353), ("IPR000082", 892, 1015)} <= intervals
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("IMPG2", "ENSG00000081148")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"]["retina"] == "282.9"
edge, = [e for e in record("partners") if e["preferredName_B"] == "PRPH2"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000193391", 9606, 0.849, 0, 0.774)
studies = record("studies")["result"]
for pmid, doi in [("36109576", "10.1038/s41598-022-19910-1"), ("36206764", "10.1016/j.stemcr.2022.09.004")]:
    assert doi in {i["value"] for i in studies[pmid]["articleids"] if i["idtype"] == "doi"}
print("Verified IMPG2 sequence, model, family boundaries, RNA, association scores and two primary citations.")
