"""Verify human POC1B sequence coordinates and primary source identifiers."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q8TC44" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().splitlines()
seq = "".join(lines)
assert header.split()[0] == ">NP_758440.1" and seq == identity["sequence"]["value"]
assert len(seq) == 478 and (seq[66], seq[105]) == ("Q", "R")
model, = [m for m in record("model") if m["entryId"] == "AF-Q8TC44-F1"]
assert model["entryId"] == "AF-Q8TC44-F1" and model["sequence"] == seq
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 478, 77.44)
intervals = {
    (entry["metadata"]["accession"], f["start"], f["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8TC44"
    for location in protein["entry_protein_locations"] for f in location["fragments"]
}
assert {("IPR036322", 7, 297), ("IPR050505", 15, 452)} <= intervals
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("POC1B", "ENSG00000139323")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
assert atlas["RNA tissue specific nTPM"] is None
edge, = [e for e in record("partners") if e["preferredName_B"] == "POC1A"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000323302", 9606, 0.999, 0.999, 0.072)
study = record("studies")["result"]["25018096"]
ids = {item["idtype"]: item["value"] for item in study["articleids"]}
assert ids["doi"] == "10.1016/j.ajhg.2014.06.012" and ids["pmc"] == "PMC4129401"
print("Verified POC1B sequence, variant sites, model, domains, RNA, network scores and retinal study citation.")
