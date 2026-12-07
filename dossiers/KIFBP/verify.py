"""Verify KIFBP clinical numbering, sequences and human 7RYP polymers."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def verify_transcript(name, accession, cds_start, protein):
    source = (root / f"{name}.gb").read_text()
    version = re.search(r"^VERSION\s+(\S+)$", source, re.MULTILINE)
    assert version is not None and version[1] == accession
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", source, re.MULTILINE)
    assert cds is not None and int(cds[1]) == cds_start
    translation = re.search(r'/translation="([^"]+)"', source)
    assert translation is not None and "".join(translation[1].split()) == protein
    _, origin = source.split("ORIGIN", 1)
    sequence = "".join(re.findall(r"[acgt]+", origin)).upper()
    coding_sequence = sequence[cds_start - 1:int(cds[2])]
    assert (coding_sequence[249:252], coding_sequence[267:270]) == ("GAG", "CGA")


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96EK5", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_056449.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_015634.4"} in refseq["properties"]
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_056449.1" and len(sequence) == 621
assert identity["sequence"]["value"] == sequence
assert (sequence[65], sequence[83], sequence[89]) == ("G", "E", "R")
verify_transcript("transcript", "NM_015634.4", 31, sequence)
verify_transcript("kazusa", "AB033105.1", 36, sequence[:65] + "S" + sequence[66:])

structure = record("structure")
assert (structure["rcsb_id"], structure["rcsb_entry_container_identifiers"]["pubmed_id"]) == ("7RYP", 34797717)
assert structure["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
assert structure["rcsb_entry_info"]["resolution_combined"] == [4.8]
motor = record("kif15")
assert (motor["primaryAccession"], motor["organism"]["taxonId"]) == ("Q9NS87", 9606)
for name, chain_id, uniprot, expected in [
    ("entity1", "A", "Q9NS87", motor["sequence"]["value"][:375]),
    ("entity2", "B", "Q96EK5", sequence),
]:
    entity = record(name)
    ids = entity["rcsb_polymer_entity_container_identifiers"]
    assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == ([chain_id], [uniprot])
    assert {source["ncbi_taxonomy_id"] for source in entity["rcsb_entity_source_organism"]} == {9606}
    assert "".join(entity["entity_poly"]["pdbx_seq_one_letter_code_can"].split()) == expected

model, = [model for model in record("model") if model["entryId"] == "AF-Q96EK5-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 621, 90.31,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96EK5"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR011990", 88, 307), ("IPR022083", 247, 613)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("KIFBP", "ENSG00000198954")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edges = {edge["preferredName_B"]: edge for edge in record("partners")}
for partner, score, experimental in [("KIF15", 0.925, 0.9), ("KIF18A", 0.966, 0.954)]:
    edge = edges[partner]
    assert (edge["stringId_A"], edge["ncbiTaxonId"]) == ("9606.ENSP00000354848", 9606)
    assert (edge["score"], edge["escore"]) == (score, experimental)

studies = record("studies")["result"]
for pmid, doi in [
    ("15883926", "10.1086/431244"),
    ("34797717", "10.1126/sciadv.abj9812"),
    ("23427148", "10.1093/hmg/ddt083"),
    ("32939943", "10.1002/humu.24097"),
    ("33252036", "10.7554/eLife.61481"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified KIFBP clinical coordinate mapping, both human 7RYP chains and public annotations.")
