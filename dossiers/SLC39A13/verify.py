"""Verify SLC39A13 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96H72", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 3
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_001121697.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_001128225.3"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_001121697.2"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 371
assert sequence[10] == "M" and sequence[73] == "G"
assert sequence[10:][63] == "G" and sequence[161:164] == "FLA"

model, = [model for model in record("model") if model["entryId"] == "AF-Q96H72-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 371, 75.31)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96H72"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR003689", 66, 366) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("SLC39A13", "ENSG00000165915")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "SLC39A11"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000354689", 9606, 0.829, 0, 0.829)

studies = record("studies")["result"]
for pmid, doi in [
    ("18513683", "10.1016/j.ajhg.2008.05.001"),
    ("18985159", "10.1371/journal.pone.0003642"),
    ("21917916", "10.1074/jbc.M111.256784"),
    ("23213233", "10.1073/pnas.1211775110"),
    ("25007800", "10.15252/emmm.201303809"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified SLC39A13 reference sequence, variant coordinates, model, domains, RNA, SLC39A11 edge and five primary citations.")
