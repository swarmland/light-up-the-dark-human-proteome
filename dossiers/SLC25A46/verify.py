"""Verify SLC25A46 reference, clinical codons and public annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96AG3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_620128.1"
]
assert refseq["isoformId"] == "Q96AG3-1"
assert {"key": "NucleotideSequenceId", "value": "NM_138773.4"} in refseq["properties"]
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_620128.1" and len(sequence) == 418
assert identity["sequence"]["value"] == sequence
assert (sequence[141], sequence[256], sequence[334], sequence[339]) == ("T", "R", "E", "R")

transcript = (root / "transcript.gb").read_text()
assert re.search(r"^VERSION\s+NM_138773\.4$", transcript, re.MULTILINE)
assert '/protein_id="NP_620128.1"' in transcript
translation = re.search(r'/translation="([^"]+)"', transcript)
assert translation is not None and "".join(translation[1].split()) == sequence
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
assert cds is not None
_, origin = transcript.split("ORIGIN", 1)
nucleotides = "".join(re.findall(r"[acgt]+", origin)).upper()
codon_start = int(cds[1]) - 1 + 1017
assert nucleotides[codon_start:codon_start + 3] == "CGC"

entry = record("structure")
assert (entry["rcsb_id"], entry["rcsb_entry_container_identifiers"]["pubmed_id"]) == ("8TMU", 40749828)
assert entry["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert entry["rcsb_entry_info"]["resolution_combined"] == [2.9]
peptide = record("peptide")
ids = peptide["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["E"], ["Q96AG3"])
assert peptide["entity_poly"]["pdbx_seq_one_letter_code_can"] == sequence[97:107]

model, = [model for model in record("model") if model["entryId"] == "AF-Q96AG3-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 418, 73.94,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96AG3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR023395", 77, 413), ("IPR039158", 1, 417)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("SLC25A46", "ENSG00000164209")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "MFN2"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000348211", 9606, 0.766, 0.526,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("26168012", "10.1038/ng.3354"),
    ("27390132", "10.15252/emmm.201506159"),
    ("36977595", "10.26508/lsa.202301914"),
    ("28057766", "10.1091/mbc.E16-07-0545"),
    ("40749828", "10.1016/j.jbc.2025.110542"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified SLC25A46 references, human variant sites, peptide coverage and public annotations.")
