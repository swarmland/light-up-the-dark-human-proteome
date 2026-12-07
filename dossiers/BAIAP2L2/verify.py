"""Verify the human accession and the numeric claims in the dossier."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q6UXY1"
assert identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["entryVersion"] == 168
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *chain = (root / "refseq.fa").read_text().splitlines()
assert header.split()[0] == ">NP_079321.3"
sequence = identity["sequence"]["value"]
assert len(sequence) == 529 and sequence == "".join(chain)

model = record("model")[0]
assert (model["entryId"], model["latestVersion"]) == ("AF-Q6UXY1-F1", 6)
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 529)
assert model["sequence"] == sequence
assert model["globalMetricValue"] == 69.88 and model["fractionPlddtVeryLow"] == 0.403

entry = record("pdb-entry")
assert entry["rcsb_id"] == "3OK8"
assert entry["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert entry["rcsb_entry_info"]["resolution_combined"] == [2.25]
entity = record("pdb-entity")
assert entity["rcsb_id"] == "3OK8_1"
assert entity["entity_poly"]["rcsb_sample_sequence_length"] == 222
assert {source["ncbi_taxonomy_id"] for source in entity["rcsb_entity_source_organism"]} == {10090}

matches = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q6UXY1"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR013606", 1, 239), ("IPR001452", 324, 387)} <= matches

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("BAIAP2L2", "ENSG00000128298")
assert atlas["RNA tissue specificity"] == "Group enriched"
assert atlas["RNA tissue specific nTPM"] == {"intestine": "92.8", "kidney": "36.3"}

edge = next(edge for edge in record("partners") if edge["preferredName_B"] == "CLTCL1")
assert edge["stringId_A"] == "9606.ENSP00000371085" and edge["ncbiTaxonId"] == 9606
assert (edge["score"], edge["dscore"], edge["escore"]) == (0.901, 0.9, 0)
print("BAIAP2L2 sequence, human model, mouse structure, domain intervals, expression and STRING channels verified")
