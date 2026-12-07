"""Verify SCLT1 human reference, variant and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96NL6", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_653244.2" and len(sequence) == 688
assert identity["sequence"]["value"] == sequence
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_653244.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_144643.4"} in refseq["properties"]
assert sequence[78] == "K"

for accession, start in (("NM_144643.4", 437),):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_653244.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    exons = re.findall(r"^ {5}exon\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    exon_start, exon_end = map(int, exons[4])
    assert (exon_start, exon_end) == (671, 726)
    assert (exon_start - start + 1, exon_end - start + 1) == (235, 290)
    coding = bases[start - 1:int(cds[2])]
    offset = (79 - 1) * 3
    assert coding[offset:offset + 3] == "AAA"

genome_header, *genome_lines = (root / "splice-reference.fa").read_text().splitlines()
assert genome_header.split()[0] == ">NG_034202.2:59410-59505"
reference = "".join(genome_lines)
window_start = 59410
assert reference[59443 - window_start:59499 - window_start] == coding[234:290]
donor = reference[59499 - window_start:59501 - window_start]
assert donor == "GT" and 59499 + 1 == 59500
assert donor[0] + "C" == "GC"
skipped = coding[:234] + coding[290:]
assert [skipped[i:i + 3] for i in range(234, 246, 3)] == ["GTT", "GCA", "CAG", "TGA"]

model, = [model for model in record("model") if model["entryId"] == "AF-Q96NL6-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 688, 82.12,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96NL6"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR038911", 1, 688)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("SCLT1", "ENSG00000151466")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "CEP83"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000281142", 9606, 0.991, 0,
)

studies = record("studies")["result"]
for pmid, doi in (("24285566", "10.1002/humu.22477"), ("23348840", "10.1101/gad.207043.112"), ("36407107", "10.3389/fcell.2022.1058895"),):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified SCLT1 human reference, variant and public annotations.")
