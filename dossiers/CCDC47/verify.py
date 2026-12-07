"""Verify CCDC47 human variant coordinates and translocon polymer mapping."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96A33", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_064583.2"
]
assert refseq["isoformId"] == "Q96A33-1"
assert {"key": "NucleotideSequenceId", "value": "NM_020198.3"} in refseq["properties"]
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_064583.2" and len(sequence) == 483
assert identity["sequence"]["value"] == sequence
assert (sequence[270], sequence[381], sequence[396]) == ("R", "L", "R")

for name, version in [("historical", "NM_020198.2"), ("transcript", "NM_020198.3")]:
    transcript = (root / f"{name}.gb").read_text()
    accession = re.search(r"^VERSION\s+(\S+)$", transcript, re.MULTILINE)
    assert accession is not None and accession[1] == version
    assert '/protein_id="NP_064583.2"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None
    _, origin = transcript.split("ORIGIN", 1)
    nucleotides = "".join(re.findall(r"[acgt]+", origin)).upper()
    coding = nucleotides[int(cds[1]) - 1:int(cds[2])]
    assert coding[810:813] == "CGA"
    assert coding[1143:1150] == "CTGATGA"
    deletion = coding[:1144] + coding[1145:]
    assert deletion[1143:1149] == "CGATGA"

entry = record("structure")
assert (entry["rcsb_id"], entry["rcsb_entry_container_identifiers"]["pubmed_id"]) == ("6W6L", 32820719)
assert entry["exptl"][0]["method"] == "ELECTRON MICROSCOPY"
assert entry["rcsb_entry_info"]["resolution_combined"] == [3.84]
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["entity_id"], ids["asym_ids"], ids["auth_asym_ids"], ids["uniprot_ids"]) == (
    "53", ["AB"], ["7"], ["Q96A33"],
)
assert {row["ncbi_taxonomy_id"] for row in chain["rcsb_entity_source_organism"]} == {9606}
assert "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split()) == sequence

model, = [model for model in record("model") if model["entryId"] == "AF-Q96A33-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 483, 76.81,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96A33"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR012879", 9, 481) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CCDC47", "ENSG00000108588")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "WDR83OS"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"]) == (
    "9606.ENSP00000225726", 9606, 0.989, 0.745,
)

studies = record("studies")["result"]
for pmid, doi in [
    ("30401460", "10.1016/j.ajhg.2018.09.014"),
    ("32814900", "10.1038/s41586-020-2624-y"),
    ("36261528", "10.1038/s41586-022-05336-2"),
    ("32820719", "10.7554/eLife.56889"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified CCDC47 clinical transcripts, truncations, human translocon chain and annotations.")
