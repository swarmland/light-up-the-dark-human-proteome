"""Verify the human MSMO1 reference, original patient alleles and annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q15800", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_006736.1" and len(sequence) == 293
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_006736.1"
]
assert refseq["isoformId"] == "Q15800-1"
assert {"key": "NucleotideSequenceId", "value": "NM_006745.5"} in refseq["properties"]

for version, start in ((3, 131), (5, 128)):
    transcript = (root / f"NM_006745.{version}.gb").read_text()
    assert re.search(rf"^VERSION\s+NM_006745\.{version}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_006736.1"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    for residue, ref_residue, position, ref_codon, alt_base, alt_codon in (
        (173, "H", 519, "CAT", "A", "CAA"),
        (244, "Y", 731, "TAT", "G", "TGT"),
    ):
        assert sequence[residue - 1] == ref_residue
        codon_offset = (residue - 1) * 3
        codon = bases[start - 1 + codon_offset:start + 2 + codon_offset]
        assert codon == ref_codon
        changed_base = position - 1 - codon_offset
        assert codon[:changed_base] + alt_base + codon[changed_base + 1:] == alt_codon

model, = [model for model in record("model") if model["entryId"] == "AF-Q15800-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 293, 93.81,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q15800"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR006694", 145, 274), ("IPR050307", 40, 284)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("MSMO1", "ENSG00000052802")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert float(atlas["RNA tissue specific nTPM"]["liver"]) == 537.9
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "CYP51A1"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000261507", 9606, 0.998, 0.665,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("21285510", "10.1172/JCI42650"),
    ("28673550", "10.1016/j.ymgme.2017.06.013"),
    ("33161406", "10.1159/000511126"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human MSMO1 references, both original alleles and public annotations.")
