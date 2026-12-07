"""Verify human WDR72 sequence coordinates and primary source identifiers."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q3MJ13" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().splitlines()
seq = "".join(lines)
assert header.split()[0] == ">NP_877435.3" and seq == identity["sequence"]["value"]
assert len(seq) == 1102
model, = record("model")
assert model["entryId"] == "AF-Q3MJ13-F1" and model["sequence"] == seq
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 1102, 66.75)
intervals = {
    (entry["metadata"]["accession"], f["start"], f["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q3MJ13"
    for location in protein["entry_protein_locations"] for f in location["fragments"]
}
assert ("IPR057848", 867, 1084) in intervals
assert len([i for i in intervals if i[0] == "IPR001680"]) == 7
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("WDR72", "ENSG00000166415")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"]["kidney"] == "98.7"
edge, = [e for e in record("partners") if e["preferredName_B"] == "MMP20"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000379619", 9606, 0.968, 0, 0.968)
studies = record("studies")["result"]
for pmid, doi in [
    ("19853237", "10.1016/j.ajhg.2009.09.014"),
    ("35181734", "10.1038/s41598-022-06751-1"),
    ("42045401", "10.1007/s00223-026-01521-x"),
]:
    assert doi in {i["value"] for i in studies[pmid]["articleids"] if i["idtype"] == "doi"}
print("Verified WDR72 sequence, model, family boundaries, RNA, association scores and three primary citations.")
