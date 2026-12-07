"""Verify PEX16 human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9Y5Y5", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_004804.2" and len(sequence) == 336
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_004804.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_004813.4"} in refseq["properties"]
assert sequence[175] == "R"

for accession, start in (("NM_004813.4", 67),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_004804.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (176 - 1) * 3
    assert offset - (start - 1) + 1 == 526
    codon = bases[offset:offset + 3]
    assert codon == "CGA"
    assert codon[:0] + "T" + codon[1:] == "TGA"

model, = [model for model in record("model") if model["entryId"] == "AF-Q9Y5Y5-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 336, 82.94,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9Y5Y5"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR013919", 9, 336)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("PEX16", "ENSG00000121680")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "PEX19"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000241041", 9606, 0.999, 0.999,
)

studies = record("studies")["result"]
for pmid, doi in (("9837814", "10.1086/302161"), ("16717127", "10.1083/jcb.200601036"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified PEX16 human reference, variant and public annotations.")
