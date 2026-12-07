"""Verify CPAMD8 sequence coordinates and source annotations."""
import json
import re
from pathlib import Path
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q8IZJ3", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 2
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_056507.3"
]
assert {"key": "NucleotideSequenceId", "value": "NM_015692.5"} in refseq["properties"]

header, *lines = (root / "canonical.fa").read_text().splitlines()
assert header.split()[0] == ">NP_056507.3"
sequence = "".join(lines)
assert sequence == identity["sequence"]["value"] and len(sequence) == 1885
assert sequence[1403] == "S"

model, = [model for model in record("model") if model["entryId"] == "AF-Q8IZJ3-F1"]
assert model["sequence"] == sequence
assert (
    model["latestVersion"], model["uniprotStart"], model["uniprotEnd"],
    model["globalMetricValue"],
) == (6, 1, 1885, 72.69)

intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q8IZJ3"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR011625", 455, 626), ("IPR011626", 1121, 1429), ("IPR002350", 1711, 1756)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("CPAMD8", "ENSG00000160111")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"seminal vesicle": "34.6"}

edge, = [edge for edge in record("partners") if edge["preferredName_B"] == "ADAMTSL4"]
assert (
    edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["escore"], edge["tscore"],
) == ("9606.ENSP00000498697", 9606, 0.483, 0, 0.463)

studies = record("studies")["result"]
for pmid, doi in [
    ("27839872", "10.1016/j.ajhg.2016.09.022"),
    ("32274568", "10.1007/s00439-020-02164-0"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

historical = (root / "historical.gb").read_text()
assert re.search(r"^VERSION\s+NM_015692\.2$", historical, re.MULTILINE)
assert '/protein_id="NP_056507.2"' in historical
translation = re.search(r'/translation="([^"]+)"', historical)
assert translation is not None
clinical_sequence = "".join(translation[1].split())
assert len(clinical_sequence) == 1932 and clinical_sequence[47:] == sequence
assert clinical_sequence[1450] == sequence[1403] == "S"

cds = re.search(r"^     CDS +([0-9]+)\.\.([0-9]+)", historical, re.MULTILINE)
origin = re.search(r"^ORIGIN[ \t]*\n(.*?)^//", historical, re.MULTILINE | re.DOTALL)
assert cds is not None and origin is not None
nucleotides = "".join(re.findall("[acgt]+", origin[1]))
coding_sequence = nucleotides[int(cds[1]) - 1:int(cds[2])]
assert coding_sequence[4350:4353] == "tcc"

print("Verified CPAMD8 clinical and canonical reference coordinates, model, family, RNA and association.")
