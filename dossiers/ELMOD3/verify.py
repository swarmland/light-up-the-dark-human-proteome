"""Verify ELMOD3 sequence coordinates and source annotations."""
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
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96FG2", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
canonical = fasta("canonical", "NP_001128494.1")
alternate = fasta("alternate", "NP_115589.2")
assert canonical == identity["sequence"]["value"] and len(canonical) == 381
assert len(alternate) == 391 and alternate[:314] == canonical[:314]
assert canonical[314] != alternate[314]
assert (canonical[170], canonical[264]) == ("H", "L")

models = {model["entryId"]: model for model in record("model")}
for entry_id, sequence, confidence in [
    ("AF-Q96FG2-F1", canonical, 75.81),
    ("AF-Q96FG2-6-F1", alternate, 69.0),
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
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96FG2"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR006816", 157, 324), ("IPR050868", 38, 325)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("ELMOD3", "ENSG00000115459")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "ELMOD1"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000386248", 9606, 0.763, 0, 0.763)

studies = record("studies")["result"]
for pmid, doi in [
    ("24039609", "10.1371/journal.pgen.1003774"),
    ("29713870", "10.1007/s00439-018-1885-0"),
    ("31628468", "10.1093/hmg/ddz240"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified ELMOD3 reference chains, variant sites, two models, domains, RNA, ELMOD1 edge and three primary citations.")
