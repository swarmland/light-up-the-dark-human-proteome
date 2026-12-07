"""Verify FAM149B1 human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96BN6", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_775483.1" and len(sequence) == 582
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_775483.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_173348.2"} in refseq["properties"]
assert sequence[146] == "Q"

for accession, start in (("NM_173348.1", 222), ("NM_173348.2", 222),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_775483.1"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    offset = start - 1 + (147 - 1) * 3
    assert offset - (start - 1) + 1 == 439
    codon = bases[offset:offset + 3]
    assert codon == "CAG"
    assert codon[:0] + "T" + codon[1:] == "TAG"

    coding = bases[start - 1:int(cds[2])]
    assert coding[355:357] == "AG"
    altered = coding[:355] + coding[357:]
    offset = (119 - 1) * 3
    assert sequence[118] == "K" and coding[offset:offset + 3] == "AAG"
    assert altered[offset:offset + 3] == "ATT"
    codons = [altered[i:i + 3] for i in range(offset, len(altered), 3)]
    assert next(i + 1 for i, codon in enumerate(codons) if codon in {"TAA", "TAG", "TGA"}) == 18

model, = [model for model in record("model") if model["entryId"] == "AF-Q96BN6-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 582, 51.97,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96BN6"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR022194", 114, 179), ("IPR039630", 1, 579)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("FAM149B1", "ENSG00000138286")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "TBC1D32"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000242505", 9606, 0.999, 0.999,
)

studies = record("studies")["result"]
for pmid, doi in (("30905400", "10.1016/j.ajhg.2019.02.018"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified FAM149B1 human reference, variant and public annotations.")
