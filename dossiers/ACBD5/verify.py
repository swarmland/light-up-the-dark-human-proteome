"""Verify human ACBD5 isoforms, Trp489Ter, and 3FLV chain mapping."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q5T8D3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_001339500.1" and len(sequence) == 534
assert identity["sequence"]["value"] == sequence
references = {
    (row["id"], row["isoformId"], prop["value"])
    for row in identity["uniProtKBCrossReferences"] if row["database"] == "RefSeq"
    for prop in row["properties"] if prop["key"] == "NucleotideSequenceId"
}
assert {
    ("NP_001339500.1", "Q5T8D3-1", "NM_001352571.1"),
    ("NP_663736.2", "Q5T8D3-3", "NM_145698.5"),
} <= references

for accession, protein, length, position, residue in (
    ("NM_001352571.1", "NP_001339500.1", 534, 1494, 498),
    ("NM_145698.5", "NP_663736.2", 525, 1467, 489),
):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert f'/protein_id="{protein}"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None
    residues = "".join(translation[1].split())
    assert len(residues) == length and residues[residue - 1] == "W"
    assert residues[-362:] == sequence[-362:]
    if protein == "NP_001339500.1":
        assert residues == sequence
    else:
        assert residues[-363] != sequence[-363]
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = int(cds[1]) - 1 + (residue - 1) * 3
    assert residue * 3 == position
    codon = bases[offset:offset + 3]
    assert codon == "TGG" and codon[:2] + "A" == "TGA"

structure = record("structure")
assert structure["rcsb_id"] == "3FLV"
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [1.7]
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["A", "B"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
alignment, = chain["rcsb_polymer_entity_align"]
assert (alignment["provenance_source"], alignment["reference_database_accession"]) == ("SIFTS", "Q5T8D3")
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 24, "length": 96, "ref_beg_seq_id": 41}]
chain_sequence = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert len(chain_sequence) == 119 and chain_sequence[23:] == sequence[40:136]

model, = [model for model in record("model") if model["entryId"] == "AF-Q5T8D3-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 534, 56.69,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q5T8D3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000582", 41, 130), ("IPR016347", 34, 534)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("ACBD5", "ENSG00000107897")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "VAPA"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000365049", 9606, 0.989, 0.973,
)

studies = record("studies")["result"]
for pmid, doi in (
    ("27799409", "10.1136/jmedgenet-2016-104132"),
    ("27899449", "10.1074/jbc.M116.760090"),
    ("33427402", "10.1002/ajmg.a.62073"),
):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human ACBD5 isoforms, Trp489Ter, 3FLV and public annotations.")
