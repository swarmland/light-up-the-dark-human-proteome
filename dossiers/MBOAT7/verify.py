"""Verify the human MBOAT7 isoforms, family frameshift and 8ERC mapping."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96N66", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_077274.3" and len(sequence) == 472
assert identity["sequence"]["value"] == sequence
references = {
    (row["id"], row["isoformId"], prop["value"])
    for row in identity["uniProtKBCrossReferences"] if row["database"] == "RefSeq"
    for prop in row["properties"] if prop["key"] == "NucleotideSequenceId"
}
assert {
    ("NP_077274.3", "Q96N66-1", "NM_024298.5"),
    ("NP_001139528.1", "Q96N66-2", "NM_001146056.3"),
} <= references

for accession, protein, length, left, right, residue, amino_acid, new_codon, stop in (
    ("NM_024298.5", "NP_077274.3", 472, 126, 145, 43, "L", "CAC", 69),
    ("NM_001146056.3", "NP_001139528.1", 399, 34, 53, 12, "P", "ACA", 27),
):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert f'/protein_id="{protein}"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None
    residues = "".join(translation[1].split())
    assert len(residues) == length and residues[residue - 1] == amino_acid
    if length == 472:
        assert residues == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    coding = bases[int(cds[1]) - 1:int(cds[2])]
    assert coding[left - 1:right] == "CCTGTTCACCTGTGGCCCCC"
    altered = coding[:left - 1] + coding[right:]
    offset = (residue - 1) * 3
    assert altered[offset:offset + 3] == new_codon
    codons = [altered[i:i + 3] for i in range(offset, len(altered), 3)]
    assert next(i + 1 for i, codon in enumerate(codons) if codon in {"TAG", "TGA", "TAA"}) == stop

structure = record("structure")
assert structure["rcsb_id"] == "8ERC"
assert structure["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
assert structure["rcsb_entry_info"]["resolution_combined"] == [3.7]
assert structure["rcsb_entry_info"]["deposited_modeled_polymer_monomer_count"] == 441
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["A"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
alignment, = chain["rcsb_polymer_entity_align"]
assert (alignment["provenance_source"], alignment["reference_database_accession"]) == ("SIFTS", "Q96N66")
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 1, "length": 472, "ref_beg_seq_id": 1}]
chain_sequence = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert len(chain_sequence) == 484 and chain_sequence[:472] == sequence

model, = [model for model in record("model") if model["entryId"] == "AF-Q96N66-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 472, 92.0,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96N66"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR004299", 102, 377), ("IPR049941", 5, 458)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("MBOAT7", "ENSG00000125505")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert float(atlas["RNA tissue specific nTPM"]["adrenal gland"]) == 127.7
edge, = [row for row in record("partners") if row["preferredName_B"] == "LCLAT1"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000245615", 9606, 0.937, 0,
)

studies = record("studies")["result"]
for pmid, doi in (("27616480", "10.1016/j.ajhg.2016.07.019"), ("37316513", "10.1038/s41467-023-38932-5")):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human MBOAT7 isoforms, 20-base deletion, cryo-EM construct and public annotations.")
