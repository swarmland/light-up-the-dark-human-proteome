"""Verify TANGO2 human accessions, clinical coordinates and structure."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q6ICL3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_690870.3"
]
assert refseq["isoformId"] == "Q6ICL3-1"
assert {"key": "NucleotideSequenceId", "value": "NM_152906.7"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_690870.3"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 276
assert sequence[153] == "G"

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_152906\.5$", historical, re.MULTILINE)
assert '/protein_id="NP_690870.3"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None and "".join(translation[1].split()) == sequence
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", historical, re.MULTILINE)
assert cds is not None
_, origin = historical.split("ORIGIN", 1)
nucleotides = "".join(re.findall(r"[acgt]+", origin)).upper()
coding_start = int(cds[1]) - 1
codon_start = coding_start + 459
assert nucleotides[codon_start:codon_start + 3] == "GGG"

structure = record("structure")
ids = structure["rcsb_entry_container_identifiers"]
assert (structure["rcsb_id"], ids["pubmed_id"]) == ("8SV7", 41924852)
assert ids["non_polymer_entity_ids"] == ["2"]
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [1.53]
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A", "B"], ["Q6ICL3"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {9606}
assert "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split()) == sequence
alignment, = chain["rcsb_polymer_entity_align"]
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 1, "length": 276, "ref_beg_seq_id": 1}]
assert record("ligand")["pdbx_entity_nonpoly"]["comp_id"] == "SO4"

model, = [model for model in record("model") if model["entryId"] == "AF-Q6ICL3-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 276, 95.38,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q6ICL3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR008551", 1, 275) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TANGO2", "ENSG00000183597")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"heart muscle": "73.8"}
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "SH3GL2"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000403645", 9606, 0.819, 0.819,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("26805781", "10.1016/j.ajhg.2015.12.008"),
    ("26805782", "10.1016/j.ajhg.2015.12.009"),
    ("36961129", "10.7554/eLife.85345"),
    ("40015245", "10.1083/jcb.202410001"),
    ("41924852", "10.1107/S2059798326001968"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified TANGO2 archived codon, human reference, crystal chains and annotations.")
