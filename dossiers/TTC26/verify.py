"""Verify TTC26 human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("A0AVF1", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_079202.2" and len(sequence) == 554
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_079202.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_024926.4"} in refseq["properties"]
assert sequence[262] == "N"

for accession, start in (("NM_024926.4", 81),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_079202.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (263 - 1) * 3
    assert offset - (start - 1) + 2 == 788
    codon = bases[offset:offset + 3]
    assert codon == "AAT"
    assert codon[:1] + "G" + codon[2:] == "AGT"

transcript = (root / "NM_001144923.3.gb").read_text()
assert re.search(r"^VERSION\s+NM_001144923\.3$", transcript, re.MULTILINE)
assert '/protein_id="NP_001138395.1"' in transcript
translation = re.search(r'/translation="([^"]+)"', transcript)
assert translation is not None
alternate = "".join(translation[1].split())
assert alternate == sequence[:45] + sequence[76:]
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
assert cds is not None and int(cds[1]) == 81
bases = "".join(re.findall(r"[acgt]+", transcript.split("ORIGIN", 1)[1])).upper()
coding = bases[int(cds[1]) - 1:int(cds[2])]
assert 3 * (232 - 1) + 2 == 695 and coding[693:696] == "AAT"

model, = [model for model in record("model") if model["entryId"] == "AF-A0AVF1-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 554, 91.56,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "A0AVF1"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR030511", 1, 553), ("IPR064053", 61, 553)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TTC26", "ENSG00000105948")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "IFT81"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000419279", 9606, 0.999, 0.969,
)

studies = record("studies")["result"]
for pmid, doi in (("31595528", "10.1002/hep.30982"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified TTC26 human reference, variant and public annotations.")
