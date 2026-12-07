"""Verify ACP4 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9BZG2", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_149059.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_033068.3"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_149059.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 426
assert "".join(sequence[site - 1] for site in (76, 85, 111, 128, 133, 238)) == "RLRAES"

model, = [model for model in record("model") if model["entryId"] == "AF-Q9BZG2-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 426, 87.62)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9BZG2"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000560", 32, 316), ("IPR033379", 32, 46), ("IPR033379", 282, 298)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("ACP4", "ENSG00000142513")
assert atlas["RNA tissue specificity"] == "Group enriched"
assert atlas["RNA tissue specific nTPM"] == {"skin 1": "1.1", "testis": "3.5"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "AMTN"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000270593", 9606, 0.728, 0, 0.719)

studies = record("studies")["result"]
for pmid, doi in [
    ("27843125", "10.1016/j.ajhg.2016.09.018"),
    ("36183038", "10.1038/s41598-022-20684-9"),
    ("41964880", "10.1007/s00223-026-01512-y"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified ACP4 reference sequence, variant sites, model, domains, RNA, AMTN edge and three primary citations.")
