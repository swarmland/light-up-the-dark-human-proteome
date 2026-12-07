"""Verify ABHD12 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8N2K0", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_001035937.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_001042472.3"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_001035937.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 398
assert (sequence[112], sequence[351]) == ("D", "R")

model, = [model for model in record("model") if model["entryId"] == "AF-Q8N2K0-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 398, 84.81)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8N2K0"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000073", 169, 274), ("IPR029058", 143, 391)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("ABHD12", "ENSG00000100997")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "ABHD16A"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000365725", 9606, 0.779, 0, 0.757)

studies = record("studies")["result"]
for pmid, doi in [
    ("20797687", "10.1016/j.ajhg.2010.08.002"),
    ("23297193", "10.1073/pnas.1217121110"),
    ("30237167", "10.1074/jbc.RA118.005640"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified ABHD12 reference sequence, variant coordinates, model, domains, RNA, ABHD16A edge and three primary citations.")
