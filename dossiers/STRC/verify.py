"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q7RTU9"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 156
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_714544.1"
sequence = identity["sequence"]["value"]
assert len(sequence) == 1775 and sequence == "".join(chain)

model = record("model")[0]
assert (model["entryId"], model["latestVersion"]) == ("AF-Q7RTU9-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 1775)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 68.75

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q7RTU9"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR048992", 663, 1074), ("IPR026664", 995, 1767)} <= matches

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("STRC", "ENSG00000242866")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"] == {"brain": "40.6"}

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "CATSPER2")
assert edge["stringId_A"] == "9606.ENSP00000401513" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.992, 0.987, 0)
print("STRC sequence, model, domain intervals, expression and STRING channels verified")

assert any(x["database"] == "GeneID" and x["id"] == "161497" for x in identity["uniProtKBCrossReferences"])
functional, = record("functional-gene")["response"]["docs"]
assert (functional["symbol"], functional["locus_type"]) == ("STRC", "gene with protein product")
assert (functional["hgnc_id"], functional["entrez_id"], functional["ensembl_gene_id"]) == (
    "HGNC:16035", "161497", "ENSG00000242866"
)
pseudo, = record("genes")["response"]["docs"]
assert (pseudo["symbol"], pseudo["locus_type"]) == ("STRCP1", "pseudogene")
assert (pseudo["hgnc_id"], pseudo["entrez_id"], pseudo["ensembl_gene_id"]) == (
    "HGNC:33915", "554225", "ENSG00000166763"
)
print("Verified distinct functional gene and pseudogene identifiers")
