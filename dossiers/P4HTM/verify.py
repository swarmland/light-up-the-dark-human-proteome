"""Verify P4HTM isoforms, clinical codons and 6TP5 construct records."""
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


def verify_codon(name, accession, protein, expected_sequence, coding_position):
    record_text = (root / f"{name}.gb").read_text()
    version = re.search(r"^VERSION\s+(\S+)$", record_text, re.MULTILINE)
    assert version is not None and version[1] == accession
    assert f'/protein_id="{protein}"' in record_text
    translation = re.search(r'/translation="([^"]+)"', record_text)
    assert translation is not None and "".join(translation[1].split()) == expected_sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", record_text, re.MULTILINE)
    assert cds is not None
    _, origin = record_text.split("ORIGIN", 1)
    sequence = "".join(re.findall(r"[acgt]+", origin)).upper()
    codon_end = int(cds[1]) - 1 + coding_position
    assert coding_position % 3 == 0
    assert sequence[codon_end - 3:codon_end] == "TGG"


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9NXG6", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
accession, short = fasta("canonical")
assert accession == ">NP_808808.1" and len(short) == 502
assert identity["sequence"]["value"] == short
accession, long = fasta("long")
assert accession == ">NP_808807.2" and len(long) == 563
assert short == long[:358] + long[419:]
assert short[456] == long[517] == "W"
verify_codon("short", "NM_177939.3", "NP_808808.1", short, 1371)
verify_codon("long", "NM_177938.2", "NP_808807.2", long, 1554)

structure = record("structure")
assert (structure["rcsb_id"], structure["rcsb_entry_container_identifiers"]["pubmed_id"]) == ("6TP5", 33334883)
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.25]
entity = record("chain")
ids = entity["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A", "B"], ["Q9NXG6"])
assert {row["ncbi_taxonomy_id"] for row in entity["rcsb_entity_source_organism"]} == {9606}
deposited = "".join(entity["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert short[98] == "A"
assert deposited == "HHHHHH" + short[87:98] + "V" + short[99:]
for name, comp_id, chains in [
    ("calcium", "CA", ["O", "P", "Y", "Z"]),
    ("iron", "FE2", ["H", "T"]),
    ("analogue", "OGA", ["G", "S"]),
]:
    ligand = record(name)
    assert ligand["pdbx_entity_nonpoly"]["comp_id"] == comp_id
    assert ligand["rcsb_nonpolymer_entity_container_identifiers"]["asym_ids"] == chains

model, = [model for model in record("model") if model["entryId"] == "AF-Q9NXG6-F1"]
assert model["sequence"] == short
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 502, 81.06,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9NXG6"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR002048", 192, 252), ("IPR044862", 314, 458)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("P4HTM", "ENSG00000178467")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"choroid plexus": "161.1"}
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "EGLN2"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == (
    "9606.ENSP00000341422", 9606, 0.639, 0, 0.631,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("30940925", "10.1038/s41436-019-0503-4"),
    ("33334883", "10.1074/jbc.RA120.016542"),
    ("35908151", "10.1111/cge.14203"),
    ("17726031", "10.1074/jbc.M704988200"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified P4HTM isoforms, clinical codons, 6TP5 construct and ligands, and annotations.")
