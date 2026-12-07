"""Verify CRIPT clinical coordinates, peptide coverage and annotations."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9P021", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_054890.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_014171.6"} in refseq["properties"]
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_054890.1" and len(sequence) == 101
assert identity["sequence"]["value"] == sequence
assert (sequence[2], sequence[46]) == ("C", "F")

for name, version in [("transcript", "NM_014171.6"), ("historical", "NM_014171.4")]:
    transcript = (root / f"{name}.gb").read_text()
    accession = re.search(r"^VERSION\s+(\S+)$", transcript, re.MULTILINE)
    assert accession is not None and accession[1] == version
    assert '/protein_id="NP_054890.1"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None
    _, origin = transcript.split("ORIGIN", 1)
    nucleotides = "".join(re.findall(r"[acgt]+", origin)).upper()
    coding = nucleotides[int(cds[1]) - 1:int(cds[2])]
    assert (coding[6:9], coding[138:141]) == ("TGC", "TTT")

structure = record("structure")
assert (structure["rcsb_id"], structure["rcsb_entry_container_identifiers"]["pubmed_id"]) == ("1BE9", 8674113)
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [1.82]
pdz = record("pdz")
ids = pdz["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A"], ["P31016"])
assert {source["ncbi_taxonomy_id"] for source in pdz["rcsb_entity_source_organism"]} == {10116}
peptide = record("peptide")
assert peptide["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"] == ["B"]
assert peptide["entity_poly"]["pdbx_seq_one_letter_code_can"] == sequence[96:101]

model, = [model for model in record("model") if model["entryId"] == "AF-Q9P021-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 101, 78.75,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9P021"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR019367", 1, 100) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CRIPT", "ENSG00000119878")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "DLG4"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000238892", 9606, 0.996, 0.982,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("24389050", "10.1101/gr.160572.113"),
    ("27250922", "10.1002/ajmg.a.37780"),
    ("9581762", "10.1016/s0896-6273(00)81009-0"),
    ("8674113", "10.1016/s0092-8674(00)81307-0"),
    ("31831623", "10.1074/jbc.RA119.011050"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified CRIPT human sequence and both clinical codons, rat PDZ and peptide mapping, and annotations.")
