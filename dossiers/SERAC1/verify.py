"""Verify SERAC1 human reference, splice-donor coordinate and annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def fasta(name):
    header, *lines = (root / f"{name}.fa").read_text().strip().splitlines()
    return header.split()[0], "".join(lines)


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96JX3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_116250.3"
]
assert refseq["isoformId"] == "Q96JX3-1"
assert {"key": "NucleotideSequenceId", "value": "NM_032861.4"} in refseq["properties"]
accession, sequence = fasta("canonical")
assert accession == ">NP_116250.3" and len(sequence) == 654
assert identity["sequence"]["value"] == sequence

transcript = (root / "transcript.gb").read_text()
assert re.search(r"^VERSION\s+NM_032861\.4$", transcript, re.MULTILINE)
assert '/protein_id="NP_116250.3"' in transcript
translation = re.search(r'/translation="([^"]+)"', transcript)
assert translation is not None and "".join(translation[1].split()) == sequence
exons = re.findall(r"^ {5}exon\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
exon_start, exon_end = map(int, exons[12])
assert (exon_start, exon_end) == (1433, 1527)
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
assert cds is not None and exon_end - int(cds[1]) + 1 == 1403
_, origin = transcript.split("ORIGIN", 1)
bases = "".join(re.findall(r"[acgt]+", origin)).upper()
accession, genomic = fasta("splice-reference")
assert accession == ">NG_032889.1:55460-55561"
exon_length = exon_end - exon_start + 1
assert exon_length == 95 and 55460 + exon_length == 55555
assert genomic[:exon_length] == bases[exon_start - 1:exon_end]
assert genomic[exon_length:exon_length + 2] == "GT"

model, = [model for model in record("model") if model["entryId"] == "AF-Q96JX3-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 654, 78.31,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96JX3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR029058", 392, 647), ("IPR052374", 338, 652)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("SERAC1", "ENSG00000122335")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "AGK"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == (
    "9606.ENSP00000496731", 9606, 0.604, 0, 0.584,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("22683713", "10.1038/ng.2325"),
    ("23401890", "10.1002/mds.25228"),
    ("34751152", "10.1016/j.bbadis.2021.166298"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified SERAC1 human reference, exon 13 splice donor, model and public annotations.")
