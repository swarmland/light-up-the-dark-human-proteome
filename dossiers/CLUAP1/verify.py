"""Verify CLUAP1 reference chains, annotation values, and cited records."""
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
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96AJ1", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 4

canonical = fasta("canonical", "NP_055856.1")
short = fasta("short", "NP_079069.1")
zebrafish = fasta("zebrafish", "NP_998173.1")
assert canonical == identity["sequence"]["value"] and len(canonical) == 413
assert len(short) == 247 and short == canonical[166:]
assert (canonical[112], canonical[229], canonical[272], short[106]) == ("M", "R", "L", "L")
assert len(zebrafish) == 427

models = {model["entryId"]: model for model in record("model")}
for entry_id, sequence, confidence in (
    ("AF-Q96AJ1-F1", canonical, 77.44),
    ("AF-Q96AJ1-2-F1", short, 74.69),
):
    model = models[entry_id]
    assert model["sequence"] == sequence
    assert (
        model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
        model["globalMetricValue"],
    ) == (6, 1, len(sequence), confidence)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96AJ1"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR019366", 1, 413) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CLUAP1", "ENSG00000103351")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "IFT57"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000344392", 9606, 0.999, 0.999, 0.814)

studies = record("studies")["result"]
for pmid, doi in [("26820066", "10.1038/gim.2015.205"), ("28679688", "10.1101/mcs.a001321")]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified two human CLUAP1 chains and their models, variant sites, zebrafish reference, family, RNA, IFT57 edge and two primary citations.")
