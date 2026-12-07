"""Check the EYS dossier against saved or refreshed source responses."""

import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def fasta(name, accession):
    header, *chain = (root / f"{name}.fa").read_text().splitlines()
    assert header.split()[0] == f">{accession}"
    return "".join(chain)


identity = record("identity")
assert identity["primaryAccession"] == "Q5T1H1" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 5
products = next(c for c in identity["comments"] if c["commentType"] == "ALTERNATIVE PRODUCTS")
displayed = next(i for i in products["isoforms"] if i["isoformSequenceStatus"] == "Displayed")
assert displayed["isoformIds"] == ["Q5T1H1-3"] and displayed["name"]["value"] == "4"
sequence = identity["sequence"]["value"]
assert len(sequence) == 3165 and sequence == fasta("canonical", "NP_001278938.1")
shorter = fasta("refseq", "NP_001136272.1")
feature = next(f for f in identity["features"] if f.get("featureId") == "VSP_036709")
first, last = (feature["location"][key]["value"] for key in ("start", "end"))
assert (first, last) == (2691, 2711) and shorter == sequence[:first - 1] + sequence[last:]

models = {(m["uniprotAccession"], m["uniprotStart"], m["uniprotEnd"]) for m in record("model")}
assert models == {("Q5T1H1-4", 1, 619), ("Q5T1H1-2", 1, 594)}
domains = record("domains")
assert domains["next"] is None
counts = {
    entry["metadata"]["accession"]: len(protein["entry_protein_locations"])
    for entry in domains["results"] for protein in entry["proteins"]
    if protein["accession"].upper() == "Q5T1H1"
}
assert counts["IPR000742"] == 28 and counts["IPR001791"] == 5

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("EYS", "ENSG00000188107")
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"] == {"retina": "23.1"}
edge = next(row for row in record("partners") if row["preferredName_B"] == "ABCA4")
assert (edge["stringId_A"], edge["ncbiTaxonId"]) == ("9606.ENSP00000359655", 9606)
assert (edge["score"], edge["tscore"], edge["escore"]) == (0.894, 0.851, 0)
print("Verified EYS isoform identities, API model selection, domain counts, RNA and network evidence")

fragments = json.loads((root / "archive-coverage.json").read_text())
expected = {f"AF-Q5T1H1-F{i}-model_v6.cif.gz" for i in range(1, 11)}
assert len(fragments) == 10 and {f["file"] for f in fragments} == expected
covered = set()
for fragment in fragments:
    assert fragment["accession"] == identity["primaryAccession"]
    assert fragment["crc64"] == identity["sequence"]["crc64"]
    assert 1 <= fragment["start"] <= fragment["end"] <= len(sequence)
    covered.update(range(fragment["start"], fragment["end"] + 1))
assert covered == set(range(1, len(sequence) + 1))
print("All 3,165 canonical residues covered by ten archive fragments with matching CRC64")
