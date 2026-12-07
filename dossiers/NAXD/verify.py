"""Verify NAXD protein references and evidence annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def fasta(filename, accession):
    header, *lines = (root / filename).read_text().splitlines()
    assert header.split()[0] == f">{accession}"
    return "".join(lines)


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8IW45", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseqs = {
    (entry["id"], entry.get("isoformId"), prop["value"])
    for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq"
    for prop in entry["properties"]
    if prop["key"] == "NucleotideSequenceId"
}
assert ("NP_001229810.1", "Q8IW45-1", "NM_001242881.2") in refseqs
assert ("NP_001229811.1", None, "NM_001242882.2") in refseqs
canonical = fasta("canonical.fa", "NP_001229810.1")
clinical = fasta("clinical.fa", "NP_001229811.1")
assert canonical == identity["sequence"]["value"] and len(canonical) == 347
assert len(clinical) == 329
cytosolic = clinical[31:]
assert cytosolic == canonical[49:] and len(cytosolic) == 298 and cytosolic[0] == "M"
assert (clinical[62], clinical[307]) == (canonical[80], canonical[325]) == ("G", "R")
assert (cytosolic[31], cytosolic[276]) == ("G", "R")

model, = [model for model in record("model") if model["entryId"] == "AF-Q8IW45-F1"]
assert model["sequence"] == canonical
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 347, 89.31)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8IW45"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000631", 53, 346), ("IPR029056", 50, 345)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("NAXD", "ENSG00000213995")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "NAXE"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000311984", 9606, 0.926, 0, 0.785)

studies = record("studies")["result"]
for pmid, doi in (
    ("30576410", "10.1093/brain/awy310"),
    ("39789421", "10.1186/s11658-024-00681-8"),
):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified NAXD references, clinical residue sites, model coordinates, family, RNA, edge and studies.")
