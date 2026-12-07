"""Verify the human FAM151B reference and annotation records."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q6UXP7", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
header, *lines = (root / "canonical.fa").read_text().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_991111.2"
assert sequence == identity["sequence"]["value"] and len(sequence) == 276

model, = record("model")
assert model["entryId"] == "AF-Q6UXP7-F1" and model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 276, 94.62)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q6UXP7"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR019356", 7, 272) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("FAM151B", "ENSG00000152380")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"]["bone marrow"] == "4.4"

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "LINGO3"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000282226", 9606, 0.879, 0.817, 0.369)

study = record("study")["result"]["31949211"]
assert "10.1038/s41598-019-57398-4" in {
    item["value"] for item in study["articleids"] if item["idtype"] == "doi"
}
print("Verified FAM151B canonical sequence, model, domain, expression, network score and primary study.")
