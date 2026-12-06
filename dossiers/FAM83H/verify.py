"""Check the database claims for human FAM83H against saved or refreshed records."""

import json
import sys
from pathlib import Path

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


identity = read("identity")
assert identity["primaryAccession"] == "Q6ZRV2"
assert identity["entryAudit"]["sequenceVersion"] == 3
fasta = (root / "refseq.fa").read_text().splitlines()
assert "NP_940890.4" in fasta[0]
seq = identity["sequence"]["value"]
assert len(seq) == 1179 and seq == "".join(fasta[1:])
model, = read("model")
assert model["entryId"] == "AF-Q6ZRV2-F1" and model["sequence"] == seq
assert (model["uniprotStart"], model["uniprotEnd"]) == (1, 1179)
assert (model["globalMetricValue"], model["fractionPlddtVeryLow"]) == (49.69, 0.72)
domains = {d["metadata"]["accession"]: d for d in read("domains")["results"]}
for accession, interval in (("IPR012461", (15, 283)), ("IPR041996", (17, 281))):
    fragment, = domains[accession]["proteins"][0]["entry_protein_locations"][0]["fragments"]
    assert (fragment["start"], fragment["end"]) == interval
atlas = read("atlas")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"]["esophagus"] == "68.1"
partners = {edge["preferredName_B"]: edge for edge in read("partners")}
for partner, scores in (("CSNK1E", (0.987, 0.985)), ("ENAM", (0.811, 0))):
    edge = partners[partner]
    assert (edge["score"], edge["escore"]) == scores
print("Verified reference identity, structural coverage and confidence, domain boundaries, RNA and network evidence.")

studies = read("studies")["result"]
for pmid, doi in (("29789297", "10.1126/scisignal.aao2341"), ("32289446", "10.1016/j.cellsig.2020.109632")):
    assert studies[pmid]["uid"] == pmid
    assert studies[pmid]["elocationid"] == f"doi: {doi}"
print("Verified PMID and DOI pairs for both CK1 assay papers.")
