"""Verify CFAP53 reference, splice-donor mapping, and human annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def fasta(name):
    header, *lines = (root / name).read_text().strip().splitlines()
    return header.split()[0], "".join(lines)


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96M91", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_659457.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_145020.5"} in refseq["properties"]
accession, sequence = fasta("canonical.fa")
assert accession == ">NP_659457.2" and len(sequence) == 514
assert sequence == identity["sequence"]["value"]

transcript = (root / "transcript.gb").read_text()
assert re.search(r"^VERSION\s+NM_145020\.5$", transcript, re.MULTILINE)
assert '/protein_id="NP_659457.2"' in transcript
translation = re.search(r'/translation="([^"]+)"', transcript)
assert translation is not None and "".join(translation[1].split()) == sequence
exons = re.findall(r"^ {5}exon\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
exon_start, exon_end = map(int, exons[5])
assert (exon_start, exon_end) == (1088, 1304)
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
assert cds is not None and exon_end - int(cds[1]) + 1 == 1213
_, origin = transcript.split("ORIGIN", 1)
transcript_bases = "".join(re.findall(r"[acgt]+", origin)).upper()
accession, genomic_bases = fasta("splice-reference.fa")
assert accession == ">NG_042815.1:28407-28630"
exon_length = exon_end - exon_start + 1
assert exon_length == 217 and 28407 + exon_length == 28624
assert genomic_bases[:exon_length] == transcript_bases[exon_start - 1:exon_end]
assert genomic_bases[exon_length:exon_length + 2] == "GT"

model, = [model for model in record("model") if model["entryId"] == "AF-Q96M91-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 514, 86.0,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96M91"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR043596", 24, 510), ("IPR043597", 158, 485)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CFAP53", "ENSG00000172361")
assert atlas["RNA tissue specificity"] == "Group enriched"
assert atlas["RNA tissue specific nTPM"] == {
    "choroid plexus": "19.4", "fallopian tube": "26.8", "testis": "76.5",
}
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "MNS1"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == (
    "9606.ENSP00000381553", 9606, 0.947, 0.807, 0.52,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("22577226", "10.1136/jmedgenet-2011-100457"),
    ("25504577", "10.1002/humu.22738"),
    ("26531781", "10.1002/humu.22928"),
    ("28621423", "10.1387/ijdb.160442yc"),
    ("33347437", "10.1371/journal.pgen.1009232"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified CFAP53 human reference, exon 6 splice donor, model, and annotations.")
