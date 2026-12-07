"""Verify UNC45A sequence coordinates and source annotations."""
import json
import re
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9H3U1", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_061141.2"
]
assert {"key": "NucleotideSequenceId", "value": "NM_018671.5"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_061141.2"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 944
assert (sequence[236], sequence[276], sequence[437]) == ("L", "R", "V")

model, = [model for model in record("model") if model["entryId"] == "AF-Q9H3U1-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 944, 86.12)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9H3U1"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR011990", 20, 137), ("IPR024660", 314, 530)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("UNC45A", "ENSG00000140553")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "HSP90AA1"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000407487", 9606, 0.986, 0.958, 0.668)

studies = record("studies")["result"]
for pmid, doi in [
    ("29429573", "10.1016/j.ajhg.2018.01.009"),
    ("35575086", "10.1172/JCI154997"),
    ("35421597", "10.1016/j.jcmgh.2022.04.006"),
    ("40125554", "10.1172/jci.insight.185508"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_018671\.4$", historical, re.MULTILINE)
assert '/protein_id="NP_061141.2"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None and "".join(translation[1].split()) == sequence

short_header, *short_lines = (root / "short.fa").read_text().splitlines()
assert short_header.split()[0] == ">NP_001034764.1"
short = "".join(short_lines)
assert len(short) == 929 and short == sequence[:2] + sequence[17:]
assert (short[261], short[422]) == (sequence[276], sequence[437]) == ("R", "V")
short_refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_001034764.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_001039675.2"} in short_refseq["properties"]

structure = record("nmr")
assert structure["rcsb_id"] == "2DBA"
assert structure["exptl"][0]["method"] == "SOLUTION NMR"
assert structure["pdbx_nmr_ensemble"]["conformers_submitted_total_number"] == 20
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A"], ["Q9H3U1"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {9606}
deposited = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert len(deposited) == 148 and deposited == "GSSGSSG" + sequence[:135] + "SGPSSG"

print("Verified UNC45A references, clinical residues, NMR construct, predicted model and public annotations.")
