"""Map otogelin family variants between the canonical and AlphaFold-modeled chains."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


def fasta(name, accession):
    header, *lines = (root / name).read_text().splitlines()
    assert header.split()[0] == accession
    return "".join(lines)


identity = record("identity")
assert identity["primaryAccession"] == "Q6ZRI0" and identity["organism"]["taxonId"] == 9606
assert identity["entryAudit"]["sequenceVersion"] == 3
canonical = fasta("canonical.fa", ">NP_001264198.1")
short = fasta("isoform2.fa", ">sp|Q6ZRI0-2|OTOG_HUMAN")
assert len(canonical) == 2925 and canonical == identity["sequence"]["value"]
assert len(short) == 1508
edits = [f for f in identity["features"] if f["type"] == "Alternative sequence" and f["description"] == "in isoform 2"]
reconstructed = canonical
for edit in sorted(edits, key=lambda f: f["location"]["start"]["value"], reverse=True):
    start = edit["location"]["start"]["value"] - 1
    stop = edit["location"]["end"]["value"]
    replacement, = edit["alternativeSequence"].get("alternativeSequences", [""])
    reconstructed = reconstructed[:start] + replacement + reconstructed[stop:]
assert reconstructed == short
model, = record("model")
assert model["entryId"] == "AF-Q6ZRI0-2-F1" and model["sequence"] == short
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 1508, 59.94)
shared = canonical[1249:2433]
assert short.count(shared) == 1 and short.index(shared) == 255
for site, mapped, aa in [(1838, 844, "A"), (2116, 1122, "P"), (2187, 1193, "R")]:
    assert mapped == short.index(shared) + 1 + (site - 1250)
    assert canonical[site - 1] == short[mapped - 1] == aa
domain, = [e for e in record("domains")["results"] if e["metadata"]["accession"] == "IPR001846"]
protein, = [p for p in domain["proteins"] if p["accession"].upper() == "Q6ZRI0"]
intervals = [(f["start"], f["end"]) for loc in protein["entry_protein_locations"] for f in loc["fragments"]]
assert sorted(intervals) == [(141, 322), (503, 688), (975, 1152), (2101, 2289)]
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"], atlas["RNA tissue specificity"]) == ("OTOG", "ENSG00000188162", "Tissue enhanced")
assert atlas["RNA tissue specific nTPM"]["pituitary gland"] == "1.2"
edge, = [e for e in record("partners") if e["preferredName_B"] == "STRC"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000382323", 9606, 0.958, 0.063, 0.79)
study = record("studies")["result"]["23122587"]
assert any(i["idtype"] == "doi" and i["value"] == "10.1016/j.ajhg.2012.09.012" for i in study["articleids"])
print("Verified both human OTOG chains, three mapped sites, four VWD intervals, expression, STRING and pedigree citation.")
