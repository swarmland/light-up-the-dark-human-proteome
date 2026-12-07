"""Verify IFT122 human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9HBG6", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_443715.1" and len(sequence) == 1241
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_443715.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_052989.3"} in refseq["properties"]
assert sequence[501] == "V"

for accession, start in (("NM_052989.3", 108),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_443715.1"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (502 - 1) * 3
    assert offset - (start - 1) + 2 == 1505
    codon = bases[offset:offset + 3]
    assert codon == "GTG"
    assert codon[:1] + "G" + codon[2:] == "GGG"

transcript = (root / "NM_052985.4.gb").read_text()
assert re.search(r"^VERSION\s+NM_052985\.4$", transcript, re.MULTILINE)
assert '/protein_id="NP_443711.2"' in transcript
translation = re.search(r'/translation="([^"]+)"', transcript)
assert translation is not None
longer = "".join(translation[1].split())
assert len(longer) == 1292 and longer[:91] + longer[142:] == sequence
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
assert cds is not None
bases = "".join(re.findall(r"[acgt]+", transcript.split("ORIGIN", 1)[1])).upper()
coding = bases[int(cds[1]) - 1:int(cds[2])]
assert 3 * (553 - 1) + 2 == 1658 and coding[1656:1659] == "GTG"

structure = record("structure")
assert structure["rcsb_id"] == "8BBE"
assert structure["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
assert structure["rcsb_entry_info"]["resolution_combined"] == [3.5]
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["C"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
alignment, = chain["rcsb_polymer_entity_align"]
assert alignment["reference_database_accession"] == "Q9HBG6"
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 1, "length": 1241, "ref_beg_seq_id": 1}]
construct = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert construct == sequence[:207] + "XXXXXX" + sequence[213:]
assert construct[501] == "V"

model, = [model for model in record("model") if model["entryId"] == "AF-Q9HBG6-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 1241, 82.88,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9HBG6"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR039857", 1, 1239), ("IPR056152", 356, 609)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("IFT122", "ENSG00000163913")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert float(atlas["RNA tissue specific nTPM"]["testis"]) == 44.2
edge, = [row for row in record("partners") if row["preferredName_B"] == "IFT43"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000296266", 9606, 0.999, 0.999,
)

studies = record("studies")["result"]
for pmid, doi in (("20493458", "10.1016/j.ajhg.2010.04.012"), ("24689072", "10.1002/mgg3.44"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified IFT122 human reference, variant and public annotations.")
