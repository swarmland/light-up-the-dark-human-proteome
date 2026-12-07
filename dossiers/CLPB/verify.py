"""Verify CLPB human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9H078", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_110440.1" and len(sequence) == 707
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_110440.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_030813.6"} in refseq["properties"]
assert sequence[416] == "R"

for accession, start in (("NM_030813.6", 58),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_110440.1"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (417 - 1) * 3
    assert offset - (start - 1) + 1 == 1249
    codon = bases[offset:offset + 3]
    assert codon == "CGA"
    assert codon[:0] + "T" + codon[1:] == "TGA"

structure = record("structure")
assert structure["rcsb_id"] == "7TTR"
assert structure["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.96]
chain = record("chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == list("ABCDEF")
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9606
alignment, = chain["rcsb_polymer_entity_align"]
assert (alignment["provenance_source"], alignment["reference_database_accession"]) == ("SIFTS", "Q9H078")
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 4, "length": 581, "ref_beg_seq_id": 127}]
construct = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert construct == "GGS" + sequence[126:]
assert construct[293] == "R"

model, = [model for model in record("model") if model["entryId"] == "AF-Q9H078-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 707, 71.75,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9H078"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR003593", 373, 527), ("IPR019489", 571, 660)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CLPB", "ENSG00000162129")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert float(atlas["RNA tissue specific nTPM"]["testis"]) == 120.0
edge, = [row for row in record("partners") if row["preferredName_B"] == "CLPP"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000294053", 9606, 0.971, 0.707,
)

studies = record("studies")["result"]
for pmid, doi in (("25597511", "10.1016/j.ajhg.2014.12.020"), ("36745679", "10.1371/journal.pbio.3001987"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified CLPB human reference, variant and public annotations.")
