"""Verify CFAP300 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9BRQ4", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 3
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_116319.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_032930.3"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_116319.2"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 267
assert "".join(sequence[site - 1] for site in (52, 67, 121)) == "QFR"

model, = [model for model in record("model") if model["entryId"] == "AF-Q9BRQ4-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 267, 93.69)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9BRQ4"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR029416", 11, 262) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CFAP300", "ENSG00000137691")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {
    "choroid plexus": "23.0", "fallopian tube": "27.4", "testis": "28.2",
}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "PIH1D3"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000414390", 9606, 0.77, 0, 0.747)

studies = record("studies")["result"]
for pmid, doi in [
    ("29727692", "10.1016/j.ajhg.2018.03.024"),
    ("29727693", "10.1016/j.ajhg.2018.03.025"),
    ("30916986", "10.1165/rcmb.2018-0260OC"),
    ("40806783", "10.3390/ijms26157655"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified CFAP300 reference sequence, variant sites, model, domains, RNA, PIH1D3 edge and four primary citations.")
