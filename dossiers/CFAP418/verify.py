"""Verify the human CFAP418 sequence, source records and cited study identifiers."""
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
assert identity["primaryAccession"] == "Q96NL8" and identity["organism"]["taxonId"] == 9606
assert identity["genes"][0]["geneName"]["value"] == "CFAP418"
assert identity["entryAudit"]["sequenceVersion"] == 1
header, *lines = (root / "canonical.fa").read_text().splitlines()
seq = "".join(lines)
assert header.split()[0] == ">NP_808880.1" and seq == identity["sequence"]["value"]
assert len(seq) == 207 and (seq[165], seq[176], seq[181]) == ("L", "R", "Q")
model, = record("model")
assert model["entryId"] == "AF-Q96NL8-F1" and model["sequence"] == seq
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (6, 1, 207, 74.88)
family, = record("domains")["results"]
assert family["metadata"]["accession"] == "IPR029239"
protein, = family["proteins"]
assert protein["accession"].upper() == "Q96NL8"
region, = protein["entry_protein_locations"][0]["fragments"]
assert (region["start"], region["end"]) == (1, 207)
atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"], atlas["RNA tissue specificity"]) == ("CFAP418", "ENSG00000156172", "Low tissue specificity")
edge, = [e for e in record("partners") if e["preferredName_B"] == "FAM161A"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"]) == ("9606.ENSP00000286688", 9606, 0.744, 0.374, 0.591)
studies = record("studies")["result"]
for pmid, doi in [("22177090", "10.1016/j.ajhg.2011.11.015"), ("29440555", "10.1523/JNEUROSCI.2964-17.2018"), ("37971880", "10.1172/jci.insight.162621")]:
    assert studies[pmid]["elocationid"] == "doi: " + doi
print("Verified human CFAP418 identity, variant residues, model, family, RNA, STRING and three primary citations.")
