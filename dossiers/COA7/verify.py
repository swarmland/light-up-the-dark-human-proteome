"""Verify COA7 human sequence, Tyr137Cys, and crystal construct mapping."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96BR5", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_075565.2" and len(sequence) == 231
assert identity["sequence"]["value"] == sequence and sequence[136] == "Y"
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_075565.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_023077.3"} in refseq["properties"]

for version, start in ((2, 41), (3, 22)):
    transcript = (root / f"NM_023077.{version}.gb").read_text()
    assert re.search(rf"^VERSION\s+NM_023077\.{version}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_075565.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (137 - 1) * 3
    assert offset - (start - 1) + 2 == 410
    codon = bases[offset:offset + 3]
    assert codon == "TAC" and codon[0] + "G" + codon[2] == "TGC"

structure = record("structure")
assert structure["rcsb_id"] == "7MQZ"
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.39]
assert structure["rcsb_entry_info"]["deposited_modeled_polymer_monomer_count"] == 209
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["A"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
alignment, = chain["rcsb_polymer_entity_align"]
assert (alignment["provenance_source"], alignment["reference_database_accession"]) == ("SIFTS", "Q96BR5")
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 6, "length": 231, "ref_beg_seq_id": 1}]
chain_sequence = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert chain_sequence == "GPLGS" + sequence

model, = [model for model in record("model") if model["entryId"] == "AF-Q96BR5-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 231, 95.31,
)
repeats = {
    (fragment["start"], fragment["end"])
    for entry in record("domains")["results"] if entry["metadata"]["accession"] == "IPR006597"
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96BR5"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert repeats == {(34, 66), (68, 104), (108, 146), (147, 183), (184, 219)}

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("COA7", "ENSG00000162377")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "SCO1"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000360593", 9606, 0.730, 0.371,
)

studies = record("studies")["result"]
for pmid, doi in (("27683825", "10.1136/jmedgenet-2016-104194"), ("35210360", "10.1073/pnas.2110357119")):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human COA7 sequence, Tyr137Cys, crystal construct and public annotations.")
