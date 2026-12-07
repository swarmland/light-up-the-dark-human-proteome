"""Verify TTLL5 sequence coordinates and source annotations."""
import json
import re
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q6EMB2", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 3
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_055887.3"
]
assert {"key": "NucleotideSequenceId", "value": "NM_015072.5"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_055887.3"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 1281
assert (sequence[133], sequence[528], sequence[542], sequence[1117]) == ("L", "E", "E", "W")

model, = [model for model in record("model") if model["entryId"] == "AF-Q6EMB2-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 1281, 61.41)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q6EMB2"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR004344", 62, 407) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TTLL5", "ENSG00000119685")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"testis": "53.7"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "RPGR"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000298832", 9606, 0.642, 0, 0.640)

studies = record("studies")["result"]
for pmid, doi in [
    ("24791901", "10.1016/j.ajhg.2014.04.003"),
    ("27162334", "10.1073/pnas.1523201113"),
    ("41941273", "10.1083/jcb.202508020"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_015072\.4$", historical, re.MULTILINE)
assert '/protein_id="NP_055887.3"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None and "".join(translation[1].split()) == sequence

rpgr_header, *rpgr_lines = (root / "rpgr.fa").read_text().splitlines()
assert rpgr_header.split()[0] == ">NP_001030025.1"
rpgr = "".join(rpgr_lines)
assert len(rpgr) == 1152

structure = record("structure")
assert structure["rcsb_id"] == "9PHH"
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.8]
assert structure["rcsb_entry_info"]["deposited_modeled_polymer_monomer_count"] == 164
chain = record("ttll5-chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A"], ["Q6EMB2"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {9606}
deposited = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
expected = "S" + sequence[657:820] + "GSAGSAAGSGEFLPETGG" + rpgr[1125:1152]
assert len(deposited) == 209 and deposited == expected

print("Verified TTLL5 human references, variant sites, predicted model, 9PHH fusion and public annotations.")
