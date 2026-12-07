"""Verify both C19orf12 references and the shared 11-base frameshift."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9NSK7", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 4
header, *lines = (root / "canonical.fa").read_text().strip().splitlines()
sequence = "".join(lines)
assert header.split()[0] == ">NP_113636.2" and len(sequence) == 141
assert identity["sequence"]["value"] == sequence and sequence[57] == "G"
refseq, = [
    row for row in identity["uniProtKBCrossReferences"]
    if row["database"] == "RefSeq" and row["id"] == "NP_113636.2"
]
assert refseq["isoformId"] == "Q9NSK7-4"
assert {"key": "NucleotideSequenceId", "value": "NM_031448.6"} in refseq["properties"]

for accession, protein, prefix, deletion_start, deletion_end, first_change in (
    ("NM_001031726.3", "NP_001026896.2", "MERLKSHKPAT", 204, 214, 69),
    ("NM_031448.6", "NP_113636.2", "", 171, 181, 58),
):
    transcript = (root / f"{accession}.gb").read_text()
    assert re.search(rf"^VERSION\s+{re.escape(accession)}$", transcript, re.MULTILINE)
    assert f'/protein_id="{protein}"' in transcript
    translation = re.search(r'/translation="([^"]+)"', transcript)
    assert translation is not None and "".join(translation[1].split()) == prefix + sequence
    cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
    assert cds is not None
    origin = transcript.split("ORIGIN", 1)[1]
    bases = "".join(re.findall(r"[acgt]+", origin)).upper()
    coding = bases[int(cds[1]) - 1:int(cds[2])]
    assert coding[deletion_start - 1:deletion_end] == "CGGGGGGCTGT"
    mutant = coding[:deletion_start - 1] + coding[deletion_end:]
    offset = (first_change - 1) * 3
    assert coding[offset - 3:offset + 3] == "GTCGGG"
    assert mutant[offset - 3:offset + 3] == "GTTAGG"
    altered_codons = [mutant[i:i + 3] for i in range(offset, offset + 30, 3)]
    assert altered_codons == ["AGG", "TGC", "CTG", "GAT", "GAC", "AAG", "TGG", "ACA", "GTT", "TAA"]

model, = [model for model in record("model") if model["entryId"] == "AF-Q9NSK7-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 141, 60.06,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9NSK7"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert ("IPR033369", 1, 141) in intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("C19orf12", "ENSG00000131943")
assert atlas["RNA tissue specificity"] == "Low tissue specificity"
edge, = [row for row in record("partners") if row["preferredName_B"] == "PLA2G6"]
assert (edge["stringId_A"], edge["ncbiTaxonId"], edge["score"], edge["tscore"]) == (
    "9606.ENSP00000376103", 9606, 0.842, 0.833,
)

studies = record("studies")["result"]
for pmid, doi in (("21981780", "10.1016/j.ajhg.2011.09.007"), ("23269600", "10.1212/WNL.0b013e31827e07be")):
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified human C19orf12 references, shared 11-base deletion and public annotations.")
