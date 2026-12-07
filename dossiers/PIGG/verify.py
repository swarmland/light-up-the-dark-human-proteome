"""Verify PIGG sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q5H8A4", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_001120650.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_001127178.3"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_001120650.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 983
assert sequence[546] == "W"

model, = [model for model in record("model") if model["entryId"] == "AF-Q5H8A4-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 983, 83.12)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q5H8A4"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR037674", 62, 335), ("IPR045687", 650, 968)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("PIGG", "ENSG00000174227")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "PIGF"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000415203", 9606, 0.998, 0.972, 0.359)

studies = record("studies")["result"]
for pmid, doi in [
    ("26996948", "10.1016/j.ajhg.2016.02.007"),
    ("28581210", "10.1002/humu.23268"),
    ("34113002", "10.1038/s41436-021-01215-9"),
    ("35603428", "10.15252/embr.202154352"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified PIGG reference sequence, variant site, model, domains, RNA, PIGF edge and four primary citations.")
