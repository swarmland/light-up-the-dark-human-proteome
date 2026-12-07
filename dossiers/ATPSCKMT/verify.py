"""Verify the ATPSCKMT reference and human mature substrate numbering."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def fasta(name):
    header, *lines = (root / f"{name}.fa").read_text().strip().splitlines()
    return header.split()[0], "".join(lines)


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q6P4H8", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_954584.2"
]
assert refseq["isoformId"] == "Q6P4H8-1"
assert {"key": "NucleotideSequenceId", "value": "NM_199133.4"} in refseq["properties"]
accession, enzyme = fasta("canonical")
assert accession == ">NP_954584.2" and len(enzyme) == 233
assert identity["sequence"]["value"] == enzyme and enzyme[116] == "E"

substrate = record("atp5mc1")
assert (substrate["primaryAccession"], substrate["organism"]["taxonId"]) == ("P05496", 9606)
chain, = [feature for feature in substrate["features"] if feature["type"] == "Chain"]
assert (chain["location"]["start"]["value"], chain["location"]["end"]["value"]) == (62, 136)
modification, = [
    feature for feature in substrate["features"]
    if feature["type"] == "Modified residue" and feature["description"] == "N6,N6,N6-trimethyllysine"
]
assert modification["location"]["start"]["value"] == modification["location"]["end"]["value"] == 104
assert fasta("atp5mc1")[1] == substrate["sequence"]["value"]
mature = substrate["sequence"]["value"][61:136]
assert len(mature) == 75 and mature[42] == "K"
for name, expected_accession, precursor_start, precursor_site in [
    ("atp5mc1", "NP_001002027.1", 62, 104),
    ("atp5mc2", "NP_001002031.1", 83, 125),
    ("atp5mc3", "NP_001002258.1", 68, 110),
]:
    accession, precursor = fasta(name)
    assert accession == ">" + expected_accession
    assert precursor[precursor_start - 1:] == mature
    assert precursor_site - precursor_start + 1 == 43 and precursor[precursor_site - 1] == "K"

model, = [model for model in record("model") if model["entryId"] == "AF-Q6P4H8-F1"]
assert model["sequence"] == enzyme
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 233, 81.94,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q6P4H8"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR026170", 32, 219), ("IPR029063", 55, 215)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("ATPSCKMT", "ENSG00000150756")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "CMBL"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == (
    "9606.ENSP00000422338", 9606, 0.883, 0, 0.881,
)

studies = record("studies")["result"]
for pmid, doi in [("30530489", "10.1074/jbc.RA118.005473"), ("25608518", "10.1074/mcp.M114.047456")]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified ATPSCKMT human protein, three mature substrate mappings, model, and annotations.")
