"""Verify human TPRN sequence coordinates and primary source identifiers."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q4KMQ1" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().splitlines()
seq = "".join(lines)
assert header.split()[0] == ">NP_001121700.2" and seq == identity["sequence"]["value"]
assert len(seq) == 711
model, = [m for m in record("model") if m["entryId"] == "AF-Q4KMQ1-F1"]
assert model["entryId"] == "AF-Q4KMQ1-F1" and model["sequence"] == seq
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 711, 54.44)
intervals = {
    (entry["metadata"]["accession"], f["start"], f["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q4KMQ1"
    for location in protein["entry_protein_locations"] for f in location["fragments"]
}
assert {("IPR025903", 8, 87), ("IPR025907", 469, 597)} <= intervals
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TPRN", "ENSG00000176058")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"]["pancreas"] == "89.1"
edge, = [e for e in record("partners") if e["preferredName_B"] == "CLIC5"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000387100", 9606, 0.999, 0.999, 0.556)
studies = record("studies")["result"]
for pmid, doi in [("20170899", "10.1016/j.ajhg.2010.01.030"), ("40471101", "10.1083/jcb.202408026")]:
    assert doi in {i["value"] for i in studies[pmid]["articleids"] if i["idtype"] == "doi"}
print("Verified TPRN sequence, model, family boundaries, RNA, association scores and two primary citations.")
