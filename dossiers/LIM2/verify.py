"""Check LIM2 isoforms, deposited coordinates, predicted model and database evidence."""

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
assert identity["primaryAccession"] == "P55344" and identity["organism"]["taxonId"] == 9606
assert (identity["entryAudit"]["entryVersion"], identity["entryAudit"]["sequenceVersion"]) == (191, 2)
canonical = fasta("canonical", "NP_001155220.1")
longer = fasta("longer", "NP_085915.2")
assert len(canonical) == 173 and canonical == identity["sequence"]["value"]
assert len(longer) == 215
models = {m["entryId"]: m for m in record("model")}
model = models["AF-P55344-F1"]
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"]) == (6, 1, 173)
assert model["sequence"] == canonical and model["globalMetricValue"] == 90.31
assert models["AF-P55344-2-F1"]["sequence"] == longer

entry = record("entry")
ids = entry["rcsb_entry_container_identifiers"]
assert (ids["entry_id"], ids["pubmed_id"], ids["emdb_ids"]) == ("9CBV", 40140346, ["EMD-45428"])
assert {e["method"] for e in entry["exptl"]} == {"ELECTRON CRYSTALLOGRAPHY"}
assert set(entry["rcsb_entry_info"]["resolution_combined"]) == {3.5}
entity = record("entity")
assert entity["rcsb_entity_source_organism"][0]["ncbi_taxonomy_id"] == 9606
alignment, = [a for a in entity["rcsb_polymer_entity_align"] if a["reference_database_accession"] == "P55344"]
region, = alignment["aligned_regions"]
assert region == {"entity_beg_seq_id": 46, "length": 173, "ref_beg_seq_id": 1}
assert entity["entity_poly"]["pdbx_seq_one_letter_code_can"][45:] == canonical
chain = record("chain")
assert chain["rcsb_id"] == "9CBV.A"
unobserved, = [f for f in chain["rcsb_polymer_instance_feature"] if f["type"] == "UNOBSERVED_RESIDUE_XYZ"]
missing = {(r["beg_seq_id"], r["end_seq_id"]) for r in unobserved["feature_positions"]}
assert missing == {(1, 45), (212, 218)}
covered = [pos for pos in range(1, 174) if not any(lo <= pos + 45 <= hi for lo, hi in missing)]
assert covered == list(range(1, 167))

matches = {
    (e["metadata"]["accession"], f["start"], f["end"])
    for e in record("domains")["results"] for p in e["proteins"] if p["accession"].upper() == "P55344"
    for loc in p["entry_protein_locations"] for f in loc["fragments"]
}
assert {("IPR004031", 1, 157), ("IPR003935", 29, 42)} <= matches
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("LIM2", "ENSG00000105370")
assert atlas["RNA tissue specificity"] == "Not detected" and atlas["RNA tissue specific nTPM"] is None
edge = next(e for e in record("partners") if e["preferredName_B"] == "ATP6V0B")
assert (edge["stringId_A"], edge["ncbiTaxonId"]) == ("9606.ENSP00000221973", 9606)
assert (edge["score"], edge["escore"]) == (0.987, 0.834)
print("Verified LIM2 isoforms, 9CBV chain A coverage at canonical positions 1–166 and database evidence")
