"""Verify MYO18B sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8IUG5", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_115997.5"
]
assert {"key": "NucleotideSequenceId", "value": "NM_032608.7"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_115997.5"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 2567
assert sequence[2165] == "E"

model, = [model for model in record("model") if model["entryId"] == "AF-Q8IUG5-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 2567, 59.75)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8IUG5"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR036064", 585, 1321) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("MYO18B", "ENSG00000133454")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {
    "heart muscle": "114.3", "skeletal muscle": "251.6", "tongue": "51.9",
}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "MYH7"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000386096", 9606, 0.929, 0, 0.186)

studies = record("studies")["result"]
for pmid, doi in [
    ("27858739", "10.3233/JND-150085"),
    ("27879346", "10.1534/genetics.116.192864"),
    ("28104788", "10.1093/hmg/ddx025"),
    ("42766947", "10.1016/j.nmd.2026.107420"),
    ("32877672", "10.1016/j.celrep.2020.108090"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified MYO18B reference sequence, variant coordinates, model, domains, RNA, MYH7 edge and five primary citations.")
