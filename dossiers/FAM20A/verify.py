"""Verify FAM20A sequence coordinates and source annotations."""
import json
import re
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96MK3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 4
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_060035.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_017565.4"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_060035.2"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 541
assert (sequence[135], sequence[257], sequence[330], sequence[331], sequence[477]) == ("R", "Q", "G", "N", "R")

model, = [model for model in record("model") if model["entryId"] == "AF-Q96MK3-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 541, 85.25)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96MK3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR009581", 160, 521), ("IPR024869", 4, 526)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("FAM20A", "ENSG00000108950")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"liver": "23.6"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "FAM20C"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000468308", 9606, 0.992, 0.9, 0.281)

studies = record("studies")["result"]
for pmid, doi in [
    ("23434854", "10.1159/000349989"),
    ("23468644", "10.1371/journal.pgen.1003302"),
    ("25789606", "10.7554/eLife.06120"),
    ("28432788", "10.7554/eLife.23990"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_017565\.3$", historical, re.MULTILINE)
assert '/protein_id="NP_060035.2"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None and "".join(translation[1].split()) == sequence

structure = record("structure")
assert structure["rcsb_id"] == "5WRS"
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.75]
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A", "B"], ["Q96MK3"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {9606}
deposited = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert len(deposited) == 438 and deposited == sequence[88:331] + "K" + sequence[332:526]

ligand = record("ligand")
assert ligand["pdbx_entity_nonpoly"]["comp_id"] == "ATP"
assert ligand["rcsb_nonpolymer_entity_container_identifiers"]["asym_ids"] == ["F", "H"]

print("Verified FAM20A human reference and sites, crystal chains and ligand, model and public annotations.")
