"""Verify human CYS1 sequence coordinates and primary source identifiers."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q717R9" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().splitlines()
seq = "".join(lines)
assert header.split()[0] == ">NP_001032237.1" and seq == identity["sequence"]["value"]
assert len(seq) == 158 and (seq[1], seq[7], seq[16]) == ("G", "S", "S")
model, = [m for m in record("model") if m["entryId"] == "AF-Q717R9-F1"]
assert model["entryId"] == "AF-Q717R9-F1" and model["sequence"] == seq
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 158, 64.88)
intervals = {
    (entry["metadata"]["accession"], f["start"], f["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q717R9"
    for location in protein["entry_protein_locations"] for f in location["fragments"]
}
assert {("IPR058884", 1, 158)} <= intervals
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CYS1", "ENSG00000205795")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"]["kidney"] == "117.2"
edge, = [e for e in record("partners") if e["preferredName_B"] == "PKHD1"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000371234", 9606, 0.86, 0, 0.856)
studies = record("studies")["result"]
for pmid, doi in [("34521872", "10.1038/s41598-021-97046-4"), ("41720266", "10.1016/j.kint.2026.01.023")]:
    assert doi in {i["value"] for i in studies[pmid]["articleids"] if i["idtype"] == "doi"}
print("Verified CYS1 sequence, model, family boundaries, RNA, association scores and two primary citations.")
