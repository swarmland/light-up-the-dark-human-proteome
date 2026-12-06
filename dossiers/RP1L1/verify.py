"""Verify canonical identity, model coverage, domains, tissue RNA and STRING evidence."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "Q8IWN7"
assert identity["entryAudit"]["sequenceVersion"] == 5
fasta = (root / "refseq.fa").read_text().splitlines()
assert "NP_849188.4" in fasta[0]
sequence = identity["sequence"]["value"]
assert len(sequence) == 2400 and sequence == "".join(fasta[1:])
model, = [m for m in read("model") if m["entryId"] == "AF-Q8IWN7-F1"]
assert model["sequence"] == sequence
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 2400)
assert (model["globalMetricValue"], model["fractionPlddtVeryLow"]) == (38.47, 0.852)
domain, = [d for d in read("domains")["results"] if d["metadata"]["accession"] == "IPR003533"]
assert domain["metadata"]["type"] == "domain"
locations = domain["proteins"][0]["entry_protein_locations"]
assert [(f["start"], f["end"]) for loc in locations for f in loc["fragments"]] == [(29, 116), (147, 231)]
assert read("atlas")["RNA tissue specific nTPM"]["retina"] == "41.0"
edge, = [row for row in read("partners") if row["preferredName_B"] == "MSRA"]
assert [edge[k] for k in ("score", "tscore", "ascore", "escore")] == [0.946, 0.945, 0.075, 0]
print("Verified the full reference chain, model coverage and confidence, domains, tissue RNA and association scores.")

study = read("study")["result"]["19657028"]
citations = {(item["idtype"], item["value"]) for item in study["articleids"]}
assert {("pubmed", "19657028"), ("pmc", "PMC2748320"), ("doi", "10.1523/JNEUROSCI.5854-08.2009")} <= citations
print("Verified the mouse rod physiology and association study citation.")
