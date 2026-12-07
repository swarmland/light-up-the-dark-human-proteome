"""Verify NACC1 human and mouse residue numbering and accessioned evidence."""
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
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96RE7", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_443108.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_052876.4"} in refseq["properties"]
accession, sequence = fasta("canonical.fa")
assert accession == ">NP_443108.1" and len(sequence) == 527
assert sequence == identity["sequence"]["value"]
assert sequence[297] == "R"

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_052876\.3$", historical, re.MULTILINE)
assert '/protein_id="NP_443108.1"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None and "".join(translation[1].split()) == sequence
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", historical, re.MULTILINE)
assert cds is not None
_, origin = historical.split("ORIGIN", 1)
nucleotides = "".join(re.findall(r"[acgt]+", origin)).upper()
start = int(cds[1]) - 1 + 891
assert nucleotides[start:start + 3] == "CGG"

mouse_accession, mouse = fasta("mouse.fa")
assert mouse_accession == ">NP_080064.3" and len(mouse) == 514
assert mouse[283] == "R"
assert sequence[293:308] == mouse[279:294] == "DEQYRQICNMYTMYS"

structure = record("structure")
assert (structure["rcsb_id"], structure["rcsb_entry_container_identifiers"]["pubmed_id"]) == ("8YZS", 39225042)
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.31]
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A", "B", "C", "D"], ["Q96RE7"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {9606}
assert "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split()) == "GS" + sequence[340:477]
dna = record("dna")
assert dna["entity_poly"]["rcsb_entity_polymer_type"] == "DNA"
assert dna["entity_poly"]["pdbx_seq_one_letter_code_can"] == "TTTACATGTAA"

model, = [model for model in record("model") if model["entryId"] == "AF-Q96RE7-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 527, 63.06,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96RE7"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000210", 20, 124), ("IPR018379", 374, 471)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("NACC1", "ENSG00000160877")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "NANOG"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == (
    "9606.ENSP00000292431", 9606, 0.957, 0.948, 0.21,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("28132692", "10.1016/j.ajhg.2016.12.013"),
    ("40910719", "10.1093/hmg/ddaf141"),
    ("37533751", "10.3389/fnmol.2023.1115880"),
    ("33327466", "10.3390/biomedicines8120608"),
    ("39225042", "10.1093/nar/gkae762"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified NACC1 human and mouse coordinates, human BEN/DNA crystal, and annotations.")
