"""Verify human MINAR2 annotations and the primary literature identifiers."""
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("P59773", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_001244237.1"
assert sequence == identity["sequence"]["value"] and len(sequence) == 190
assert (sequence[47], sequence[106], sequence[137]) == ("W", "K", "R")

model, = record("model")
assert model["entryId"] == "AF-P59773-F1" and model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 190, 62.38)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "P59773"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR009626", 47, 186), ("IPR039706", 46, 190)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("MINAR2", "ENSG00000186367")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"]["skeletal muscle"] == "33.0"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "GRXCR2"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000454268", 9606, 0.619, 0, 0.598)

studies = {
    article.findtext("MedlineCitation/PMID"):
        article.findtext("PubmedData/ArticleIdList/ArticleId[@IdType='doi']")
    for article in ET.parse(root / "studies.xml").findall("PubmedArticle")
}
assert studies == {
    "35727972": "10.1073/pnas.2204084119",
    "36317962": "10.7554/eLife.80865",
    "41130944": "10.1038/s41439-025-00328-w",
}
print("Verified MINAR2 canonical sequence, variant sites, model, domains, RNA, network score and three primary citations.")
