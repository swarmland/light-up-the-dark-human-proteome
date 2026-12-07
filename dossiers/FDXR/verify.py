"""Verify the human FDXR reference versions, variant coordinate and bovine template."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("P22570", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 3
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_077728.2" and len(sequence) == 491
assert identity["sequence"]["value"] == sequence and sequence[122] == "R"
updated = sequence[:122] + "Q" + sequence[123:]
long_isoform = updated[:203] + "ALLLCQ" + updated[203:]

for accession, protein, expected, residue in (
    ("NM_004110.5", "NP_004101.3", long_isoform, 392),
    ("NM_004110.6", "NP_004101.3", long_isoform, 392),
    ("NM_024417.3", "NP_077728.2", sequence, 386),
    ("NM_024417.5", "NP_077728.3", updated, 386),
):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert f'/protein_id="{protein}"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == expected
    assert expected[residue - 1] == "R"
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = int(cds[1]) - 1 + (residue - 1) * 3
    codon = bases[offset:offset + 3]
    assert codon == "CGG" and "T" + codon[1:] == "TGG"

structure = record("bovine")
assert structure["rcsb_id"] == "1CJC"
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [1.7]
chain = record("bovine-chain")
assert chain["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["A"]
organism, = chain["rcsb_entity_source_organism"]
assert organism["ncbi_taxonomy_id"] == 9913
alignment, = chain["rcsb_polymer_entity_align"]
assert (alignment["provenance_source"], alignment["reference_database_accession"]) == ("SIFTS", "P08165")
assert alignment["aligned_regions"] == [{"entity_beg_seq_id": 1, "length": 460, "ref_beg_seq_id": 33}]

model, = [model for model in record("model") if model["entryId"] == "AF-P22570-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 491, 92.12,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "P22570"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR021163", 34, 489) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("FDXR", "ENSG00000161513")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert float(atlas["RNA tissue specific nTPM"]["adrenal gland"]) == 339.7
edge, = [row for row in record("partners") if row["preferredName_B"] == "FDX1"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000416515", 9606, 0.999, 0.908,
)

studies = record("studies")["result"]
for pmid, doi in (("28965846", "10.1016/j.ajhg.2017.09.007"), ("29040572", "10.1093/hmg/ddx377")):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human FDXR reference versions, Arg392 and Arg386 mapping, and bovine template.")
