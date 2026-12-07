"""Verify CSPP1 human isoforms, historical variant coordinates and annotations."""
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
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q1MSJ5", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 4
displayed, = [
    isoform["isoformIds"]
    for comment in identity["comments"] if comment["commentType"] == "ALTERNATIVE PRODUCTS"
    for isoform in comment["isoforms"] if isoform["isoformSequenceStatus"] == "Displayed"
]
assert displayed == ["Q1MSJ5-3"]

canonical = fasta("canonical", "XP_005251362.3")
long_form = fasta("long", "NP_079066.5")
short_form = fasta("short", "NP_001278268.1")
assert canonical == identity["sequence"]["value"] and len(canonical) == 1256
assert len(long_form) == 1221 and canonical[:137] + canonical[172:] == long_form
assert len(short_form) == 876
assert long_form[217] == canonical[252] == "Q"

historical = (root / "historical.gb").read_text()
assert "VERSION     NM_024790.6" in historical
assert '/protein_id="NP_079066.5"' in historical

models = {model["entryId"]: model for model in record("model")}
for entry_id, sequence, confidence in [
    ("AF-Q1MSJ5-F1", canonical, 55.94),
    ("AF-Q1MSJ5-1-F1", long_form, 57.16),
    ("AF-Q1MSJ5-2-F1", short_form, 60.91),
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
    for protein in entry["proteins"] if protein["accession"].upper() == "Q1MSJ5"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR026708", 37, 1218), ("IPR058191", 1007, 1060)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CSPP1", "ENSG00000104218")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "CCDC14"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000262210", 9606, 0.972, 0.963, 0.237)

studies = record("studies")["result"]
for pmid, doi in [
    ("24360803", "10.1016/j.ajhg.2013.11.010"),
    ("24360807", "10.1016/j.ajhg.2013.11.015"),
    ("24360808", "10.1016/j.ajhg.2013.11.019"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified three CSPP1 transcripts or translations and model chains, variant mapping, domains, RNA, association and citations.")
