"""Verify FAM177A1 protein references and evidence annotations."""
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
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8N128", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseqs = {
    (entry["id"], entry["isoformId"], prop["value"])
    for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq"
    for prop in entry["properties"]
    if prop["key"] == "NucleotideSequenceId"
}
assert ("NP_001275951.1", "Q8N128-1", "NM_001289022.3") in refseqs
assert ("NP_775878.2", "Q8N128-2", "NM_173607.5") in refseqs
canonical = fasta("canonical.fa", "NP_001275951.1")
clinical = fasta("clinical.fa", "NP_775878.2")
assert canonical == identity["sequence"]["value"] and len(canonical) == 213
assert len(clinical) == 236 and clinical[23:] == canonical
assert (clinical[69], clinical[89], clinical[122]) == ("I", "E", "W")

models = {model["entryId"]: model for model in record("model")}
for entry, sequence, confidence in (
    ("AF-Q8N128-F1", canonical, 63.44),
    ("AF-Q8N128-2-F1", clinical, 61.56),
):
    model = models[entry]
    assert model["sequence"] == sequence
    assert (
        model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
        model["globalMetricValue"],
    ) == (6, 1, len(sequence), confidence)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8N128"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR028260", 12, 203) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("FAM177A1", "ENSG00000151327")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "VPS13B"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000280987", 9606, 0.711, 0.636, 0.220)

studies = record("studies")["result"]
for pmid, doi in (
    ("38767059", "10.1016/j.gim.2024.101166"),
    ("39331042", "10.1083/jcb.202311189"),
):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified FAM177A1 references, clinical residue sites, model coordinates, family, RNA, edge and studies.")
