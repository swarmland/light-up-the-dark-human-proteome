"""Verify SLC26A7 sequence coordinates and source annotations."""
import json
import re
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8TE54", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_439897.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_052832.4"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_439897.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 656
assert (sequence[226], sequence[499], sequence[630]) == ("R", "Q", "F")

model, = [model for model in record("model") if model["entryId"] == "AF-Q8TE54-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 656, 80.88)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8TE54"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR011547", 48, 444), ("IPR002645", 492, 641)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("SLC26A7", "ENSG00000147606")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"] == {"thyroid gland": "310.2"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "SLC5A5"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000309504", 9606, 0.651, 0, 0.572)

studies = record("studies")["result"]
for pmid, doi in [
    ("30333321", "10.1172/jci.insight.99631"),
    ("31372509", "10.1038/s42003-019-0503-6"),
    ("40817112", "10.1038/s41467-025-62792-w"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_001282356\.1$", historical, re.MULTILINE)
assert '/protein_id="NP_001269285.1"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None and "".join(translation[1].split()) == sequence

structure = record("structure")
assert structure["rcsb_id"] == "9IKV"
assert structure["rcsb_entry_container_identifiers"]["emdb_ids"] == ["EMD-60660"]
assert structure["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
assert structure["rcsb_entry_info"]["resolution_combined"] == [3.1]
assert structure["rcsb_entry_info"]["deposited_modeled_polymer_monomer_count"] == 1124
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A", "B"], ["Q8TE54"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {9606}
deposited = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert deposited == sequence

ligand = record("ligand")
assert ligand["pdbx_entity_nonpoly"]["comp_id"] == "IOD"
assert ligand["rcsb_nonpolymer_entity_container_identifiers"]["asym_ids"] == ["C", "D", "E", "F"]

print("Verified SLC26A7 human reference and sites, cryo-EM chain and ligand, model and public annotations.")
