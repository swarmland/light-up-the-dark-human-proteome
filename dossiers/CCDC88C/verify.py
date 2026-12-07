"""Verify human CCDC88C sequence, last-exon frameshift and native tail."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9P219", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 3
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_001073883.2" and len(sequence) == 2028
assert identity["sequence"]["value"] == sequence
assert sequence[1948] == "E" and sequence[2025:] == "GCV"
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_001073883.2"
]
assert refseq["isoformId"] == "Q9P219-1"
assert {"key": "NucleotideSequenceId", "value": "NM_001080414.4"} in refseq["properties"]

for version, start in ((2, 100), (4, 131)):
    transcript = (root / f"NM_001080414.{version}.gb").read_text()
    assert re.search(rf"^VERSION\s+NM_001080414\.{version}$", transcript, re.MULTILINE)
    assert '/protein_id="NP_001073883.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None and int(cds[1]) == start
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    coding = bases[start - 1:int(cds[2])]
    assert coding[5840:5842] == "AG"
    altered = coding[:5840] + coding[5842:]
    offset = (1949 - 1) * 3
    assert coding[offset:offset + 3] == "GAG"
    codons = [altered[i:i + 3] for i in range(offset, len(altered), 3)]
    assert codons[0] == "GGT"
    stop = next(i for i, codon in enumerate(codons) if codon in {"TAA", "TAG", "TGA"})
    assert stop + 1 == 26 and 1949 + stop < 2026

model, = [model for model in record("model") if model["entryId"] == "AF-Q9P219-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 2028, 64.44,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9P219"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR001715", 11, 131), ("IPR043936", 17, 161)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CCDC88C", "ENSG00000015133")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "DVL1"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000374507", 9606, 0.923, 0.488,
)

studies = record("studies")["result"]
for pmid, doi in (
    ("23042809", "10.1136/jmedgenet-2012-101190"),
    ("26126266", "10.7554/eLife.07091"),
    ("32058970", "10.1016/j.isci.2020.100859"),
):
    assert doi.lower() in {item["value"].lower() for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human CCDC88C sequence, last-exon frameshift and predicted loss of the native GCV tail.")
