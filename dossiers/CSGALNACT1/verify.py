"""Verify CSGALNACT1 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8TDX6", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_060841.5"
]
assert {"key": "NucleotideSequenceId", "value": "NM_018371.5"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_060841.5"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 532
assert "".join(sequence[site - 1] for site in (264, 384, 432)) == "NPD"

model, = [model for model in record("model") if model["entryId"] == "AF-Q8TDX6-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 532, 87.25)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8TDX6"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR008428", 254, 507), ("IPR029044", 250, 531)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CSGALNACT1", "ENSG00000147408")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"thyroid gland": "70.7"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "B3GAT3"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["dscore"],
) == ("9606.ENSP00000411816", 9606, 0.967, 0, 0.9)

studies = record("studies")["result"]
for pmid, doi in [
    ("27599773", "10.1002/humu.23070"),
    ("31325655", "10.1016/j.bone.2019.07.016"),
    ("31705726", "10.1002/humu.23952"),
    ("21148564", "10.1074/jbc.M110.159244"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified CSGALNACT1 reference sequence, variant sites, model, domains, RNA, B3GAT3 edge and four primary citations.")
