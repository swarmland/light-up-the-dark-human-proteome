"""Verify PLS1 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q14651", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_001138791.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_001145319.2"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_001138791.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 629
assert "".join(sequence[site - 1] for site in (128, 238, 269, 363)) == "FLEL"

model, = [model for model in record("model") if model["entryId"] == "AF-Q14651-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 629, 87.31)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q14651"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {
    ("IPR011992", 4, 95),
    ("IPR001715", 122, 238),
    ("IPR001715", 266, 376),
    ("IPR001715", 395, 504),
    ("IPR001715", 516, 625),
} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("PLS1", "ENSG00000120756")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"] == {"intestine": "296.8"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "FSCN2"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000336831", 9606, 0.885, 0, 0.453)

studies = record("studies")["result"]
for pmid, doi in [
    ("30872814", "10.1038/s41431-019-0372-y"),
    ("31397523", "10.1002/humu.23891"),
    ("31432506", "10.1111/cge.13626"),
    ("27811163", "10.1083/jcb.201606036"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified PLS1 reference sequence, variant sites, model, domains, RNA, FSCN2 edge and four primary citations.")
