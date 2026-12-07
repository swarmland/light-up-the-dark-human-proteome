"""Verify SLC52A2 sequence coordinates and source annotations."""
import json
import re
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9HAB3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_078807.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_024531.5"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_078807.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 445
assert (sequence[30], sequence[304], sequence[305], sequence[311], sequence[338]) == ("W", "Y", "G", "L", "L")

model, = [model for model in record("model") if model["entryId"] == "AF-Q9HAB3-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 445, 84.12)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9HAB3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR009357", 9, 444) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("SLC52A2", "ENSG00000185803")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "FLAD1"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000496184", 9606, 0.681, 0, 0.662)

studies = record("studies")["result"]
for pmid, doi in [
    ("24253200", "10.1093/brain/awt315"),
    ("40307217", "10.1038/s41467-025-59255-7"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_024531\.4$", historical, re.MULTILINE)
assert '/protein_id="NP_078807.1"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None and "".join(translation[1].split()) == sequence

structure = record("structure")
assert structure["rcsb_id"] == "8XSM"
assert structure["rcsb_entry_container_identifiers"]["emdb_ids"] == ["EMD-38622"]
assert structure["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
assert structure["rcsb_entry_info"]["resolution_combined"] == [3.01]
assert structure["rcsb_entry_info"]["deposited_modeled_polymer_monomer_count"] == 375
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A"], ["Q9HAB3"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {9606}
deposited = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert deposited == sequence

ligand = record("ligand")
assert ligand["pdbx_entity_nonpoly"]["comp_id"] == "RBF"
assert ligand["rcsb_nonpolymer_entity_container_identifiers"]["asym_ids"] == ["B", "C"]

print("Verified RFVT2 human reference and sites, cryo-EM chain and ligand, model and public annotations.")
