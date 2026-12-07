"""Verify the human TBC1D24 references and the fruit fly Skywalker crystal record."""
import json
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def fasta(filename, accession):
    header, *lines = (root / filename).read_text().splitlines()
    assert header.split()[0] == f">{accession}"
    return "".join(lines)


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9ULP9", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseqs = {
    (entry["id"], entry["isoformId"], prop["value"])
    for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq"
    for prop in entry["properties"]
    if prop["key"] == "NucleotideSequenceId"
}
assert ("NP_001186036.1", "Q9ULP9-1", "NM_001199107.2") in refseqs
assert ("NP_065756.1", "Q9ULP9-2", "NM_020705.3") in refseqs
canonical = fasta("canonical.fa", "NP_001186036.1")
short = fasta("short.fa", "NP_065756.1")
assert canonical == identity["sequence"]["value"] and len(canonical) == 559
assert len(short) == 553 and short == canonical[:321] + canonical[327:]
assert canonical[321:327] == "SVSLSK"
assert (canonical[69], canonical[292]) == (short[69], short[292]) == ("D", "R")

model, = [entry for entry in record("model") if entry["entryId"] == "AF-Q9ULP9-F1"]
assert model["sequence"] == canonical
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 559, 84.12)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9ULP9"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR000195", 42, 259), ("IPR006571", 340, 554)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("TBC1D24", "ENSG00000162065")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"

edge, = [entry for entry in record("partners") if entry["preferredName_B"] == "ARF6"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000494678", 9606, 0.945, 0.457, 0.901)

fly = record("fly")
assert (fly["primaryAccession"], fly["organism"]["taxonId"]) == ("Q9VIH7", 7227)
sky = fly["sequence"]["value"]
assert (sky[108], sky[334]) == ("D", "R")
structure = record("structure")
assert structure["rcsb_id"] == "5HJQ"
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.3]
assert structure["rcsb_entry_info"]["deposited_modeled_polymer_monomer_count"] == 284
chain = record("chain")
ids = chain["rcsb_polymer_entity_container_identifiers"]
assert (ids["auth_asym_ids"], ids["uniprot_ids"]) == (["A"], ["Q9VIH7"])
assert {source["ncbi_taxonomy_id"] for source in chain["rcsb_entity_source_organism"]} == {7227}
deposited = "".join(chain["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert len(deposited) == 376 and deposited == "MGSSHHHHHHSSGLVPRGSHMAS" + sky[:353]
assert record("ligand")["pdbx_entity_nonpoly"]["comp_id"] == "I3P"

studies = record("studies")["result"]
for pmid, doi in (
    ("24387994", "10.1016/j.ajhg.2013.12.004"),
    ("27669036", "10.1038/nsmb.3297"),
    ("20727515", "10.1016/j.ajhg.2010.07.020"),
):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified TBC1D24 human isoforms, sites, human prediction and the fly Skywalker crystal construct.")
