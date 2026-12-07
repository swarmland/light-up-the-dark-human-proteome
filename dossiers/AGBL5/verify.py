"""Verify AGBL5 sequence coordinates and source annotations."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8NDL9", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 1
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_068603.4"
]
assert {"key": "NucleotideSequenceId", "value": "NM_021831.6"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_068603.4"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 886
assert sequence[56] == "W" and sequence[515] == "E"

model, = [model for model in record("model") if model["entryId"] == "AF-Q8NDL9-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 886, 69.81)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8NDL9"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000834", 157, 570), ("IPR034286", 183, 574), ("IPR040626", 10, 140)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("AGBL5", "ENSG00000084693")
assert atlas["RNA tissue specificity"] == "Group enriched"
assert atlas["RNA tissue specific nTPM"] == {"parathyroid gland": "46.9", "testis": "180.4"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "TUBA1B"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000353249", 9606, 0.906, 0.9, 0.086)

studies = record("studies")["result"]
for pmid, doi in [
    ("26720455", "10.1167/iovs.15-17473"),
    ("27842159", "10.1167/iovs.16-20148"),
    ("39020174", "10.1038/s41586-024-07699-0"),
    ("39528655", "10.1038/s44318-024-00284-1"),
    ("39672920", "10.1038/s41431-024-01768-8"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

structure = record("structure")
assert structure["rcsb_id"] == "8V3N"
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.3]
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A"], ["Q8NDL9"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {9606}
deposited = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
expected = "N" + sequence[1:338] + "SGSGG" + sequence[424:515] + "A" + sequence[516:605]
assert len(deposited) == 524 and deposited == expected

print("Verified AGBL5 reference, Trp57, model, crystal construct, domains, RNA, association and five studies.")
