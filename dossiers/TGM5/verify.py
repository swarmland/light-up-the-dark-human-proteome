"""Verify TGM5 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("O43548", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 4
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_963925.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_201631.4"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_963925.2"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 720
assert "".join(sequence[site - 1] for site in (109, 113)) == "TG"

model, = [model for model in record("model") if model["entryId"] == "AF-O43548-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 720, 91.5)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "O43548"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR001102", 10, 121), ("IPR013808", 276, 293)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TGM5", "ENSG00000104055")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"skin 1": "37.4"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "CDSN"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000220420", 9606, 0.736, 0, 0.727)

studies = record("studies")["result"]
for pmid, doi in [
    ("16380904", "10.1086/497707"),
    ("22622422", "10.1038/jid.2012.166"),
    ("25644735", "10.1111/exd.12650"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified TGM5 reference sequence, variant sites, model, domains, RNA, CDSN edge and three primary citations.")
