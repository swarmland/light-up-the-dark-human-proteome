"""Verify C1QTNF5 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9BXJ0", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_001265360.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_001278431.2"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_001265360.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 243
assert (sequence[162], sequence[187], sequence[215]) == ("S", "P", "G")

model, = [model for model in record("model") if model["entryId"] == "AF-Q9BXJ0-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 243, 79.75)


entry = record("pdb-entry")
experiment, = entry["exptl"]
assert entry["rcsb_id"] == "4F3J" and experiment["method"] == "X-RAY DIFFRACTION"
assert entry["rcsb_entry_info"]["resolution_combined"] == [1.337]

entity = record("pdb-polymer")
organism, = entity["rcsb_entity_source_organism"]
identifiers = entity["rcsb_polymer_entity_container_identifiers"]
assert organism["ncbi_taxonomy_id"] == 9606
assert identifiers["auth_asym_ids"] == ["A"] and identifiers["uniprot_ids"] == ["Q9BXJ0"]
polymer = "".join(entity["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert polymer == "A" + sequence[102:243] + "HHHHHH" and len(polymer) == 148

molecule, = record("pdb-coverage")["4f3j"]["molecules"]
chain, = molecule["chains"]
observed, = chain["observed"]
assert chain["chain_id"] == "A"
assert (observed["start"]["author_residue_number"], observed["end"]["author_residue_number"]) == (102, 244)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9BXJ0"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR001073", 97, 238), ("IPR008160", 36, 93)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("C1QTNF5", "ENSG00000223953")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"] == {"choroid plexus": "554.7"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "MFRP"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000431140", 9606, 0.999, 0.92, 0.606)

studies = record("studies")["result"]
for pmid, doi in [
    ("12944416", "10.1093/hmg/ddg289"),
    ("22892318", "10.1016/j.jsb.2012.07.011"),
    ("28939808", "10.1038/s41598-017-11898-3"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified C1QTNF5 reference sequence, variant sites, experimental structure, model, domains, RNA, MFRP edge and three primary citations.")
