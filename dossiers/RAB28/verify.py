"""Verify human RAB28 transcripts, codon 189 and the human crystal construct."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("P51157", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_001017979.1" and len(sequence) == 221
assert identity["sequence"]["value"] == sequence
references = {
    (row["id"], row["isoformId"], prop["value"])
    for row in identity["uniProtKBCrossReferences"] if row["database"] == "RefSeq"
    for prop in row["properties"] if prop["key"] == "NucleotideSequenceId"
}
assert {
    ("NP_001017979.1", "P51157-1", "NM_001017979.3"),
    ("NP_004240.2", "P51157-2", "NM_004249.4"),
    ("NP_001153073.1", "P51157-3", "NM_001159601.2"),
} <= references

for accession, protein, length, tail in (
    ("NM_001017979.2", "NP_001017979.1", 221, "MCAVQ"),
    ("NM_001017979.3", "NP_001017979.1", 221, "MCAVQ"),
    ("NM_004249.4", "NP_004240.2", 220, "ICSVQ"),
    ("NM_001159601.2", "NP_001153073.1", 204, "STNRE"),
):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert f'/protein_id="{protein}"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None
    residues = "".join(translation[1].split())
    assert len(residues) == length and residues.endswith(tail)
    assert residues[:189] == sequence[:189] and residues[188] == "Q"
    if protein == "NP_001017979.1":
        assert residues == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None
    coding_start = int(cds[1]) - 1
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    start = coding_start + (189 - 1) * 3
    assert start - coding_start + 1 == 565
    assert bases[start:start + 3] == "CAG" and "T" + bases[start + 1:start + 3] == "TAG"

structure = record("structure")
assert structure["rcsb_id"] == "2HXS"
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [1.1]
assert "GDP-3'P-Bound" in structure["struct"]["title"]
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["A"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
alignment, = chain["rcsb_polymer_entity_align"]
assert (alignment["provenance_source"], alignment["reference_database_accession"]) == ("SIFTS", "P51157")
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 5, "length": 174, "ref_beg_seq_id": 11}]
chain_sequence = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert chain_sequence == "GSHM" + sequence[10:184]

model, = [model for model in record("model") if model["entryId"] == "AF-P51157-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 221, 84.12,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "P51157"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR001806", 8, 221), ("IPR005225", 12, 170)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("RAB28", "ENSG00000157869")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "PDE6D"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000328551", 9606, 0.907, 0.800,
)

studies = record("studies")["result"]
for pmid, doi in (("23746546", "10.1016/j.ajhg.2013.05.005"), ("30228185", "10.1074/jbc.RA118.005484")):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human RAB28 isoforms, shared Gln189 stop and 2HXS chain mapping.")
