"""Check sequence identity, structural coverage and the reported annotation values."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "Q3ZCN5"
assert identity["genes"][0]["geneName"]["value"] == "OTOGL"
assert identity["entryAudit"]["sequenceVersion"] == 6
sequence = identity["sequence"]["value"]
assert len(sequence) == 2353
proteins = {}
for record in (root / "refseq.fa").read_text().split(">")[1:]:
    header, *lines = record.splitlines()
    proteins[header.split()[0]] = "".join(lines)
assert set(proteins) == {"NP_775862.4", "NP_001365538.2", "NP_001365539.2"}
assert all(chain == sequence for chain in proteins.values())
model, = read("model")
assert model["entryId"] == "AF-Q3ZCN5-F1" and model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 2353, 72.0)
intervals = {}
for entry in read("domains")["results"]:
    intervals[entry["metadata"]["accession"]] = [
        (fragment["start"], fragment["end"])
        for match in entry["proteins"][0]["entry_protein_locations"]
        for fragment in match["fragments"]
    ]
assert intervals["IPR001846"] == [(113, 297), (472, 654), (937, 1115), (1525, 1723)]
assert intervals["IPR006207"] == [(2261, 2353)]
assert read("atlas")["RNA tissue specific nTPM"] == {"heart muscle": "4.1", "intestine": "1.5", "kidney": "4.8"}
edge, = [row for row in read("partners") if row["preferredName_B"] == "STRC"]
assert [edge[k] for k in ("score", "dscore", "tscore", "escore")] == [0.947, 0.8, 0.743, 0.063]
print("Verified three RefSeq chains, model coverage and confidence, domain intervals, RNA and STRING scores.")

study = read("study")["result"]["31776257"]
citations = {(item["idtype"], item["value"]) for item in study["articleids"]}
assert {("pubmed", "31776257"), ("pmc", "PMC6926040"), ("doi", "10.1073/pnas.1902781116")} <= citations
print("Verified the primary postnatal microscopy citation.")
