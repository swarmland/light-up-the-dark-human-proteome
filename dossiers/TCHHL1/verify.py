"""Verify TCHHL1 records and preserve the missing bulk-RNA value."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "Q5QJ38" and identity["genes"][0]["geneName"]["value"] == "TCHHL1"
assert identity["entryAudit"]["sequenceVersion"] == 1
fasta = (root / "refseq.fa").read_text().splitlines()
assert "NP_001008536.1" in fasta[0]
sequence = identity["sequence"]["value"]
assert len(sequence) == 904 and sequence == "".join(fasta[1:])
model, = read("model")
assert model["entryId"] == "AF-Q5QJ38-F1" and model["sequence"] == sequence
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 904)
assert (model["globalMetricValue"], model["fractionPlddtVeryLow"]) == (42.0, 0.856)
entries = {d["metadata"]["accession"]: d for d in read("domains")["results"]}
for accession, bounds in (("IPR034325", (2, 88)), ("IPR013787", (4, 46))):
    fragment, = entries[accession]["proteins"][0]["entry_protein_locations"][0]["fragments"]
    assert (fragment["start"], fragment["end"]) == bounds
atlas = read("atlas")
assert atlas["RNA tissue specificity"] == "Not detected"
assert atlas["RNA tissue specific nTPM"] is None
assert set(atlas["RNA tissue cell type enrichment"]) == {"Skin - Hair cortex cells", "Skin - Inner root sheath cells"}
edge, = [r for r in read("partners") if r["preferredName_B"] == "SPRR4"]
assert [edge[k] for k in ("score", "tscore", "ascore", "escore")] == [0.663, 0.651, 0.074, 0]
print("Verified sequence, model, domain intervals, bulk and cell-type RNA fields, and association scores.")

study = read("study")["result"]["33133644"]
identifiers = {item["idtype"]: item["value"] for item in study["articleids"]}
assert identifiers["pmc"] == "PMC7591909" and identifiers["doi"] == "10.1038/s41420-020-00344-5"
print("Verified the primary human keratinocyte and reconstructed epidermis study identifiers.")
