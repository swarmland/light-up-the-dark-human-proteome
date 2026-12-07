"""Verify the two human reference products and TOMT-specific dossier claims."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


def reference(record_name, fasta_name, gene, accession, refseq, length):
    identity = record(record_name)
    header, *rows = (root / fasta_name).read_text().splitlines()
    sequence = "".join(rows)
    assert identity["organism"]["taxonId"] == 9606 and identity["primaryAccession"] == accession
    assert identity["genes"][0]["geneName"]["value"] == gene
    assert "LRTOMT" in {s["value"] for s in identity["genes"][0]["synonyms"]}
    assert header.split()[0] == ">" + refseq
    assert len(sequence) == length and sequence == identity["sequence"]["value"]
    return sequence


tomt = reference("identity", "canonical.fa", "TOMT", "Q8WZ04", "NP_001138780.1", 291)
reference("lrrc51", "lrrc51.fa", "LRRC51", "Q96E66", "NP_660352.1", 192)
assert record("identity")["entryAudit"]["sequenceVersion"] == 3
assert [tomt[i - 1] for i in (81, 105, 110)] == ["R", "W", "E"]
model, = [m for m in record("model") if m["entryId"] == "AF-Q8WZ04-F1"]
assert model["sequence"] == tomt
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 291, 90.38)
intervals = {
    (entry["metadata"]["accession"], f["start"], f["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8WZ04"
    for location in protein["entry_protein_locations"] for f in location["fragments"]
}
assert {("IPR002935", 75, 288), ("IPR029063", 77, 290)} <= intervals
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"], atlas["RNA tissue specificity"]) == ("LRTOMT", "ENSG00000284922", "Group enriched")
assert atlas["RNA tissue specific nTPM"] == {"fallopian tube": "4.8", "testis": "8.5"}
edge, = [e for e in record("partners") if e["preferredName_B"] == "MAOB"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000305742", 9606, 0.989, 0, 0.886)
studies = record("studies")["result"]
for pmid, doi in [("18953341", "10.1038/ng.245"), ("28504928", "10.7554/eLife.24318")]:
    assert doi in {i["value"] for i in studies[pmid]["articleids"] if i["idtype"] == "doi"}
print("Verified TOMT and LRRC51 reference sequences, three variant sites, TOMT structure, domains, expression, association and citations.")
