"""Verify the saved human TMEM63A reference, allele and structure mapping."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("O94886", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 3
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_055513.2" and len(sequence) == 807
assert identity["sequence"]["value"] == sequence and sequence[566] == "G"
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_055513.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_014698.3"} in refseq["properties"]

for version, expected_start in ((2, 623), (3, 283)):
    transcript = (root / f"NM_014698.{version}.gb").read_text()
    assert re.search(rf"^VERSION\s+NM_014698\.{version}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_055513.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == expected_start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    codon_offset = expected_start - 1 + (567 - 1) * 3
    reference_codon = bases[codon_offset:codon_offset + 3]
    assert codon_offset - (expected_start - 1) + 1 == 1699
    assert reference_codon == "GGC" and "A" + reference_codon[1:] == "AGC"

structure = record("structure")
assert structure["rcsb_id"] == "8EHW"
assert structure["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
entry = structure["rcsb_entry_info"]
assert entry["resolution_combined"] == [3.8]
assert entry["deposited_modeled_polymer_monomer_count"] == 630
assert structure["rcsb_primary_citation"]["pdbx_database_id_PubMed"] == 37543036
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["A"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
alignment, = chain["rcsb_polymer_entity_align"]
assert (alignment["provenance_source"], alignment["reference_database_accession"]) == ("SIFTS", "O94886")
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 1, "length": 807, "ref_beg_seq_id": 1}]
chain_sequence = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert chain_sequence == sequence + "TRLEVLFQ"

model, = [model for model in record("model") if model["entryId"] == "AF-O94886-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 807, 74.06,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "O94886"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR045122", 48, 735), ("IPR003864", 422, 692), ("IPR032880", 53, 210)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TMEM63A", "ENSG00000196187")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert float(atlas["RNA tissue specific nTPM"]["brain"]) == 153.0
edges = {edge["preferredName_B"]: edge for edge in record("partners")}
for partner, combined, experimental in (("MRI1", 0.848, 0.843), ("AP3S2", 0.748, 0.742)):
    edge = edges[partner]
    assert (edge["stringId_A"], edge["ncbiTaxonId"]) == ("9606.ENSP00000355800", 9606)
    assert (edge["score"], edge["escore"]) == (combined, experimental)

studies = record("studies")["result"]
for pmid, doi in [
    ("31587869", "10.1016/j.ajhg.2019.09.011"),
    ("37543036", "10.1016/j.neuron.2023.07.006"),
    ("40694323", "10.1073/pnas.2507354122"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified TMEM63A human sequence, Gly567Ser, 8EHW chain mapping and public annotations.")
