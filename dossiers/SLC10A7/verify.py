"""Verify the SLC10A7 reference isoforms and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def fasta(name, accession):
    header, *lines = (root / f"{name}.fa").read_text().splitlines()
    assert header.split()[0] == f">{accession}"
    return "".join(lines)


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q0GE19", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2

displayed, = [
    isoform["isoformIds"]
    for comment in identity["comments"] if comment["commentType"] == "ALTERNATIVE PRODUCTS"
    for isoform in comment["isoforms"] if isoform["isoformSequenceStatus"] == "Displayed"
]
assert displayed == ["Q0GE19-2"]
refseq = {
    (entry["isoformId"], entry["id"], prop["value"])
    for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and "isoformId" in entry
    for prop in entry["properties"] if prop["key"] == "NucleotideSequenceId"
}
assert {
    ("Q0GE19-2", "NP_001025169.1", "NM_001029998.6"),
    ("Q0GE19-1", "NP_001287771.1", "NM_001300842.3"),
} <= refseq

canonical = fasta("canonical", "NP_001025169.1")
alternate = fasta("alternate", "NP_001287771.1")
assert canonical == identity["sequence"]["value"] and len(canonical) == 340
assert len(alternate) == 358 and alternate[:331] == canonical[:331]
assert alternate[331] != canonical[331]

models = {model["entryId"]: model for model in record("model")}
for entry_id, sequence, confidence in [
    ("AF-Q0GE19-F1", canonical, 85.12),
    ("AF-Q0GE19-1-F1", alternate, 84.81),
]:
    model = models[entry_id]
    assert model["sequence"] == sequence
    assert (
        model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
        model["globalMetricValue"],
    ) == (6, 1, len(sequence), confidence)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q0GE19"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR016833", 2, 332), ("IPR038770", 1, 323)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("SLC10A7", "ENSG00000120519")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "SLC10A1"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000421275", 9606, 0.916, 0, 0.916)

studies = record("studies")["result"]
for pmid, doi in [
    ("30082715", "10.1038/s41467-018-05191-8"),
    ("29878199", "10.1093/hmg/ddy213"),
    ("32350310", "10.1038/s41598-020-64006-3"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified two SLC10A7 reference chains and models, domains, RNA, SLC10A1 edge and three primary citations.")
