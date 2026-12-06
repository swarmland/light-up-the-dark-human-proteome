"""Check LRMDA identity, prediction and annotation claims against source records."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
gene = identity["genes"][0]
assert identity["primaryAccession"] == "Q9H2I8" and gene["geneName"]["value"] == "LRMDA"
assert "C10orf11" in {entry["value"] for entry in gene["orfNames"]}
assert identity["entryAudit"]["sequenceVersion"] == 1
fasta = (root / "refseq.fa").read_text().splitlines()
assert "NP_114413.1" in fasta[0]
seq = identity["sequence"]["value"]
assert len(seq) == 198 and seq == "".join(fasta[1:])
model, = read("model")
assert model["entryId"] == "AF-Q9H2I8-F1" and model["sequence"] == seq
assert (model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (1, 198, 78.0)
domains = {d["metadata"]["accession"]: d for d in read("domains")["results"]}
for acc, kind, interval in (("IPR001611", "repeat", (48, 69)), ("IPR032675", "homologous_superfamily", (3, 137))):
    entry = domains[acc]
    assert entry["metadata"]["type"] == kind
    fragment, = entry["proteins"][0]["entry_protein_locations"][0]["fragments"]
    assert (fragment["start"], fragment["end"]) == interval
atlas = read("atlas")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
assert atlas["RNA tissue specific nTPM"] is None
edge, = [row for row in read("partners") if row["preferredName_B"] == "SLC24A5"]
assert edge["score"] == edge["tscore"] == 0.761 and edge["escore"] == 0
print("Verified canonical sequence, gene names, model confidence, InterPro intervals, atlas and STRING records.")

study = read("study")["result"]["36334630"]
identifiers = {item["idtype"]: item["value"] for item in study["articleids"]}
assert identifiers["pmc"] == "PMC9703636" and identifiers["doi"] == "10.1016/j.jbc.2022.102669"
print("Verified the PMEL processing and organelle pH study identifiers.")
