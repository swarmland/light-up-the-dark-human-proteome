"""Verify DNAJC30 human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96LL9", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 3
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_115693.2" and len(sequence) == 226
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_115693.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_032317.3"} in refseq["properties"]
assert sequence[50] == "Y"

for accession, start in (("NM_032317.3", 31),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_115693.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (51 - 1) * 3
    assert offset - (start - 1) + 2 == 152
    codon = bases[offset:offset + 3]
    assert codon == "TAT"
    assert codon[:1] + "G" + codon[2:] == "TGT"

structure = record("structure")
assert structure["rcsb_id"] == "2YUA"
assert structure["exptl"][0]["method"] == "SOLUTION NMR"
assert structure["rcsb_entry_info"]["deposited_modeled_polymer_monomer_count"] == 99
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["A"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
alignment, = chain["rcsb_polymer_entity_align"]
assert (alignment["provenance_source"], alignment["reference_database_accession"]) == ("SIFTS", "Q96LL9")
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 8, "length": 86, "ref_beg_seq_id": 39}]
construct = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert construct == "GSSGSSG" + sequence[38:124] + "SGPSSG"
assert construct[19] == "Y"

model, = [model for model in record("model") if model["entryId"] == "AF-Q96LL9-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 226, 71.44,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96LL9"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR001623", 48, 114), ("IPR036869", 46, 122)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("DNAJC30", "ENSG00000176410")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "NDUFA7"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000378605", 9606, 0.991, 0.988,
)

studies = record("studies")["result"]
for pmid, doi in (("33465056", "10.1172/JCI138267"), ("35091433", "10.1136/jmedgenet-2021-108235"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified DNAJC30 human reference, variant and public annotations.")
