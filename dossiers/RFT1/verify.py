"""Verify the human RFT1 reference, Arg67Cys and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96AA3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_443091.1" and len(sequence) == 541
assert identity["sequence"]["value"] == sequence and sequence[66] == "R"
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_443091.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_052859.4"} in refseq["properties"]

for version, start in ((2, 48), (4, 36)):
    transcript = (root / f"NM_052859.{version}.gb").read_text()
    assert re.search(rf"^VERSION\s+NM_052859\.{version}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_443091.1"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (67 - 1) * 3
    assert offset - (start - 1) + 1 == 199
    codon = bases[offset:offset + 3]
    assert codon == "CGC" and "T" + codon[1:] == "TGC"

model, = [model for model in record("model") if model["entryId"] == "AF-Q96AA3-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 541, 90.38,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96AA3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR007594", 3, 530) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("RFT1", "ENSG00000163933")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "ALG11"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["tscore"], edge["escore"]) == (
    "9606.ENSP00000296292", 9606, 0.941, 0.937, 0.074,
)

studies = record("studies")["result"]
for pmid, doi in (
    ("18313027", "10.1016/j.ajhg.2007.12.021"),
    ("19267216", "10.1007/s10545-009-1108-x"),
    ("38886340", "10.1038/s41467-024-48999-3"),
):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human RFT1 reference, Arg67Cys and public annotations.")
