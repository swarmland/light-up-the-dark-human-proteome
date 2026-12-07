"""Verify VMA12 sequence coordinates and source annotations."""
import json
import re
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8N511", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_689677.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_152464.3"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_689677.1"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 208
assert (sequence[6], sequence[13], sequence[30]) == ("A", "A", "R")

model, = [model for model in record("model") if model["entryId"] == "AF-Q8N511-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 208, 80.38)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8N511"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR021013", 1, 207) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TMEM199", "ENSG00000244045")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "CCDC115"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000292114", 9606, 0.999, 0.995, 0.772)

studies = record("studies")["result"]
for pmid, doi in [
    ("26833330", "10.1016/j.ajhg.2015.12.011"),
    ("28296633", "10.7554/eLife.22693"),
    ("36724250", "10.1073/pnas.2217181120"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_152464\.2$", historical, re.MULTILINE)
assert '/protein_id="NP_689677.1"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None and "".join(translation[1].split()) == sequence

assert identity["genes"][0]["geneName"]["value"] == "VMA12"
assert "VMA12" in atlas["Gene synonym"]

yeast = record("yeast")
assert (yeast["primaryAccession"], yeast["organism"]["taxonId"]) == ("P32341", 559292)
yeast_sequence = yeast["sequence"]["value"]
assert len(yeast_sequence) == 215

structure = record("structure")
assert structure["rcsb_id"] == "8EAS"
assert structure["rcsb_entry_container_identifiers"]["emdb_ids"] == ["EMD-27984"]
assert structure["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.6]
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["B"], ["P32341"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {4932}
deposited = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert len(deposited) == 147 and deposited == yeast_sequence[:108] + "X" * 39

print("Verified human VMA12 reference, historical variants, prediction, public annotations and yeast 8EAS chain.")
