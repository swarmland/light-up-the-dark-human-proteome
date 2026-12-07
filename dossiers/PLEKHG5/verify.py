"""Verify PLEKHG5 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("O94827", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 4
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_065682.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_020631.6"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_065682.2"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 1006
assert sequence[646] == "F"
variant, = [
    feature for feature in identity["features"]
    if feature["type"] == "Natural variant" and feature["location"]["start"]["value"] == 647
    and any(source.get("id") == "17564964" for source in feature.get("evidences", []))
]
assert variant["alternativeSequence"] == {"originalSequence": "F", "alternativeSequences": ["S"]}

model, = [model for model in record("model") if model["entryId"] == "AF-O94827-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 1006, 63.56)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "O94827"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000219", 336, 528), ("IPR001849", 584, 686)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("PLEKHG5", "ENSG00000171680")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"brain": "139.7", "skin 1": "96.9"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "RHOA"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000439625", 9606, 0.943, 0.781, 0.606)

studies = record("studies")["result"]
for pmid, doi in [
    ("17564964", "10.1086/518900"),
    ("33220101", "10.1111/ene.14649"),
    ("29084947", "10.1038/s41467-017-00689-z"),
    ("39366938", "10.1038/s41467-024-52875-5"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified PLEKHG5 reference sequence, variant site, model, domains, RNA, RHOA edge and four primary citations.")
