"""Verify RAX2 reference sequences, annotation values and study identifiers."""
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
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q96IS3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
canonical = fasta("canonical", "NP_116142.1")
assert len(canonical) == 184
assert canonical == identity["sequence"]["value"] == fasta("alternate", "NP_001306003.2")
assert (canonical[86], canonical[111], canonical[155]) == ("R", "P", "A")

model, = record("model")
assert model["entryId"] == "AF-Q96IS3-F1" and model["sequence"] == canonical
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 184, 69.75)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q96IS3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR001356", 25, 89), ("IPR043562", 19, 152)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("RAX2", "ENSG00000173976")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"]["retina"] == "59.9"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "RAX"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000450456", 9606, 0.946, 0, 0.061)

studies = record("studies")["result"]
for pmid, doi in [
    ("15028672", "10.1093/hmg/ddh117"),
    ("25789692", "10.1001/jamaophthalmol.2015.0357"),
    ("30377383", "10.1038/s41436-018-0345-5"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified both RAX2 RefSeq translations, variant sites, model, domains, RNA, RAX edge and three primary citations.")
