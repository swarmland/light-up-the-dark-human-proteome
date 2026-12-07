"""Verify SLC35A2 human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("P78381", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_005651.1" and len(sequence) == 396
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_005651.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_005660.3"} in refseq["properties"]
assert sequence[330] == "V"

for accession, start in (("NM_005660.3", 11),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_005651.1"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (331 - 1) * 3
    assert offset - (start - 1) + 1 == 991
    codon = bases[offset:offset + 3]
    assert codon == "GTC"
    assert codon[:0] + "A" + codon[1:] == "ATC"

transcript = (root / "NM_001042498.3.gb").read_text()
assert re.search(r"^VERSION\s+NM_001042498\.3$", transcript, re.MULTILINE)
assert '/protein_id="NP_001035963.1"' in transcript
translation = re.search(r'/translation="([^"]+)"', transcript)
assert translation is not None
alternate = "".join(translation[1].split())
assert len(alternate) == 393 and alternate[:388] == sequence[:388]
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
assert cds is not None and int(cds[1]) == 11
bases = "".join(re.findall(r"[acgt]+", transcript.split("ORIGIN", 1)[1])).upper()
assert bases[1000:1003] == "GTC"

model, = [model for model in record("model") if model["entryId"] == "AF-P78381-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 396, 79.62,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "P78381"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR007271", 22, 353), ("IPR037185", 113, 184)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("SLC35A2", "ENSG00000102100")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "UGT1A6"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000416002", 9606, 0.991, 0,
)

studies = record("studies")["result"]
for pmid, doi in (("23561849", "10.1016/j.ajhg.2013.03.012"), ("24115232", "10.1002/humu.22446"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified SLC35A2 human reference, variant and public annotations.")
