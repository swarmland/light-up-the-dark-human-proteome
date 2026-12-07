"""Verify CLMP sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9H6B4", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_079045.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_024769.5"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_079045.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 373
assert sequence[123] == "V"

model, = [model for model in record("model") if model["entryId"] == "AF-Q9H6B4-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 373, 76.75)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9H6B4"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR007110", 29, 116), ("IPR007110", 135, 224), ("IPR042454", 1, 373)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CLMP", "ENSG00000166250")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "OCLN"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000405577", 9606, 0.611, 0, 0.596)

studies = record("studies")["result"]
for pmid, doi in [
    ("22155368", "10.1053/j.gastro.2011.11.038"),
    ("27352967", "10.1038/ejhg.2016.58"),
    ("29361518", "10.1242/dmm.032128"),
    ("39763071", "10.1111/cge.14678"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified CLMP reference sequence, variant site, model, domains, RNA, OCLN edge and four primary citations.")
