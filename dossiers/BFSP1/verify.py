"""Verify human filensin accession mapping, cleavage coordinates and database evidence."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q12934" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 3
header, *rows = (root / "canonical.fa").read_text().splitlines()
sequence = "".join(rows)
assert header.split()[0] == ">NP_001186.1"
assert sequence == identity["sequence"]["value"] and len(sequence) == 665
assert sequence[347] == "D" and sequence[428:440] == "EDVPDGGQISKG"
model, = [m for m in record("model") if m["entryId"] == "AF-Q12934-F1"]
assert model["sequence"] == sequence
assert (model["uniprotStart"], model["uniprotEnd"], model["latestVersion"], model["globalMetricValue"]) == (1, 665, 6, 63.78)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q12934"
    for location in protein["entry_protein_locations"] for fragment in location["fragments"]
}
assert {("IPR039008", 39, 320), ("IPR042358", 1, 665)} <= intervals
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"], atlas["RNA tissue specificity"]) == ("BFSP1", "ENSG00000125864", "Low tissue specificity")
edges = {e["preferredName_B"]: e for e in record("partners")}
for partner, combined, experimental in [("BFSP2", 0.999, 0.869), ("MIP", 0.769, 0)]:
    edge = edges[partner]
    assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == ("9606.ENSP00000367104", 9606, combined, experimental)
studies = record("studies")["result"]
assert set(studies["uids"]) == {"17225135", "24379646", "37371051"}
assert "recessive" in studies["17225135"]["title"] and "dominant" in studies["24379646"]["title"]
assert studies["37371051"]["elocationid"] == "doi: 10.3390/cells12121580"
print("Verified filensin sequence and tail numbering, model, domains, RNA, STRING channels and primary citations.")
