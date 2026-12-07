"""Verify human TMEM114 sequence coordinates and primary source identifiers."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "B3SHH9" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().splitlines()
seq = "".join(lines)
assert header.split()[0] == ">NP_001139808.1" and seq == identity["sequence"]["value"]
assert len(seq) == 223 and (seq[34], seq[105]) == ("I", "F")
assert (seq[54], seq[88]) == ("N", "N")
model, = record("model")
assert model["entryId"] == "AF-B3SHH9-F1" and model["sequence"] == seq
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 223, 82.12)
intervals = {
    (entry["metadata"]["accession"], f["start"], f["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "B3SHH9"
    for location in protein["entry_protein_locations"] for f in location["fragments"]
}
assert {("IPR004031", 17, 207), ("IPR039951", 1, 223)} <= intervals
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TMEM114", "ENSG00000232258")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"]["seminal vesicle"] == "15.4"
edge, = [e for e in record("partners") if e["preferredName_B"] == "LIM2"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000484263", 9606, 0.931, 0, 0.931)
studies = record("studies")["result"]
for pmid, doi in [("17492639", "10.1002/humu.20545"), ("21689651", "10.1016/j.febslet.2011.05.060")]:
    assert doi in {i["value"] for i in studies[pmid]["articleids"] if i["idtype"] == "doi"}
print("Verified TMEM114 sequence, variant residues, model, family boundaries, RNA, association scores and two primary citations.")
