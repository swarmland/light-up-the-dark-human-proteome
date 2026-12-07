"""Verify MIA3 human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q5JRA6", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_940953.2" and len(sequence) == 1907
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_940953.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_198551.4"} in refseq["properties"]
assert sequence[1206] == "R"

for accession, start in (("NM_198551.4", 15),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_940953.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (1207 - 1) * 3
    assert offset - (start - 1) + 3 == 3621
    codon = bases[offset:offset + 3]
    assert codon == "AGA"
    assert codon[:2] + "G" + codon[3:] == "AGG"

transcript = (root / "NM_001324062.1.gb").read_text()
assert re.search(r"^VERSION\s+NM_001324062\.1$", transcript, re.MULTILINE)
assert '/protein_id="NP_001310991.1"' in transcript
translation = re.search(r'/translation="([^"]+)"', transcript)
assert translation is not None
longer = "".join(translation[1].split())
assert len(longer) == 1931 and longer[:1754] + longer[1778:] == sequence
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
assert cds is not None and int(cds[1]) == 10
bases = "".join(re.findall(r"[acgt]+", transcript.split("ORIGIN", 1)[1])).upper()
coding = bases[int(cds[1]) - 1:int(cds[2])]
assert coding[3618:3621] == "AGA"
assert re.search(r"^ {5}exon\s+3619\.\.3640$", transcript, re.MULTILINE)
assert coding[3609:3631] == "GTGAAGGATAGAGTATATCAAG"
skipped = coding[:3609] + coding[3631:]
offset = (1204 - 1) * 3
assert coding[offset:offset + 3] == "GTG" and skipped[offset:offset + 3] == "TCA"
codons = [skipped[i:i + 3] for i in range(offset, len(skipped), 3)]
assert next(i + 1 for i, codon in enumerate(codons) if codon in {"TAA", "TAG", "TGA"}) == 10

structure = record("structure")
assert structure["rcsb_id"] == "7R3M"
assert structure["exptl"][0]["method"] == "SOLUTION NMR"
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["A"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
mapping, = chain["rcsb_polymer_entity_align"]
assert mapping["reference_database_accession"] == "Q5JRA6"
assert mapping["aligned_regions"] == [{"entity_beg_seq_id": 1, "length": 112, "ref_beg_seq_id": 20}]
construct = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert sequence[19] == "V" and construct == "M" + sequence[20:131]

model, = [model for model in record("model") if model["entryId"] == "AF-Q5JRA6-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 1907, 51.72,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q5JRA6"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR001452", 45, 107), ("IPR051500", 666, 1906)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("MIA3", "ENSG00000154305")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "SEC23A"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000340900", 9606, 0.983, 0.818,
)

studies = record("studies")["result"]
for pmid, doi in (("32101163", "10.7554/eLife.51319"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified MIA3 human reference, variant and public annotations.")
