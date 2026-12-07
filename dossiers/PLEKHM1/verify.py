"""Verify PLEKHM1 splice coordinates, protein reference, and 5DPS fusion."""
import json
from pathlib import Path
import re
import sys


root = Path(sys.argv[1])


def record(name):
    return json.loads((root / f"{name}.json").read_text())


def fasta(name):
    header, *lines = (root / f"{name}.fa").read_text().strip().splitlines()
    return header.split()[0], "".join(lines)


identity = record("identity")
assert (identity["primaryAccession"], identity["organism"]["taxonId"]) == ("Q9Y4G2", 9606)
assert identity["entryAudit"]["sequenceVersion"] == 3
refseq, = [
    entry for entry in identity["uniProtKBCrossReferences"]
    if entry["database"] == "RefSeq" and entry["id"] == "NP_055613.1"
]
assert {"key": "NucleotideSequenceId", "value": "NM_014798.3"} in refseq["properties"]
accession, sequence = fasta("canonical")
assert accession == ">NP_055613.1" and len(sequence) == 1056
assert identity["sequence"]["value"] == sequence

transcript = (root / "transcript.gb").read_text()
assert re.search(r"^VERSION\s+NM_014798\.3$", transcript, re.MULTILINE)
assert '/protein_id="NP_055613.1"' in transcript
translation = re.search(r'/translation="([^"]+)"', transcript)
assert translation is not None and "".join(translation[1].split()) == sequence
exons = re.findall(r"^ {5}exon\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
exon_start, exon_end = map(int, exons[2])
assert (exon_start, exon_end) == (160, 407)
cds = re.search(r"^ {5}CDS\s+(\d+)\.\.(\d+)$", transcript, re.MULTILINE)
assert cds is not None and exon_end - int(cds[1]) + 1 == 296
_, origin = transcript.split("ORIGIN", 1)
transcript_bases = "".join(re.findall(r"[acgt]+", origin)).upper()
accession, genomic_bases = fasta("splice-reference")
assert accession == ">NG_012932.1:17634-17888"
exon_length = exon_end - exon_start + 1
assert exon_length == 248 and 17634 + exon_length == 17882
assert genomic_bases[:exon_length] == transcript_bases[exon_start - 1:exon_end]
assert genomic_bases[exon_length:exon_length + 2] == "GT"

structure = record("structure")
assert (structure["rcsb_id"], structure["rcsb_entry_container_identifiers"]["pubmed_id"]) == ("5DPS", 28655748)
assert structure["exptl"][0]["method"] == "X-RAY DIFFRACTION"
assert structure["rcsb_entry_info"]["resolution_combined"] == [2.0]
fusion = record("chain")
ids = fusion["rcsb_polymer_entity_container_identifiers"]
assert ids["auth_asym_ids"] == ["A", "B", "C"]
assert set(ids["uniprot_ids"]) == {"Q9Y4G2", "O95166"}
partner = record("gabarap")
assert (partner["primaryAccession"], partner["organism"]["taxonId"]) == ("O95166", 9606)
partner_sequence = partner["sequence"]["value"]
peptide = sequence[626:638]
assert peptide == "VRPQQEDEWVNV"
deposited = "".join(fusion["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
assert deposited == "GS" + peptide + "GS" + partner_sequence[1:117]

model, = [model for model in record("model") if model["entryId"] == "AF-Q9Y4G2-F1"]
assert model["sequence"] == sequence
assert (model["latestVersion"], model["uniprotStart"], model["uniprotEnd"], model["globalMetricValue"]) == (
    6, 1, 1056, 65.81,
)
intervals = {
    (entry["metadata"]["accession"], fragment["start"], fragment["end"])
    for entry in record("domains")["results"]
    for protein in entry["proteins"] if protein["accession"].upper() == "Q9Y4G2"
    for location in protein["entry_protein_locations"]
    for fragment in location["fragments"]
}
assert {("IPR004012", 41, 183), ("IPR001849", 534, 627), ("IPR001849", 684, 779),
        ("IPR025258", 846, 1050)} <= intervals

atlas = record("atlas")
assert (atlas["Gene"], atlas["Ensembl"]) == ("PLEKHM1", "ENSG00000225190")
assert atlas["RNA tissue specificity"] == "Tissue enhanced"
assert atlas["RNA tissue specific nTPM"] == {"esophagus": "29.0"}
edges = {edge["preferredName_B"]: edge for edge in record("partners")}
for partner_name, scores in [("RAB7A", (0.999, 0.995)), ("GABARAP", (0.991, 0.813))]:
    edge = edges[partner_name]
    assert (edge["stringId_A"], edge["ncbiTaxonId"]) == ("9606.ENSP00000389913", 9606)
    assert (edge["score"], edge["escore"]) == scores

studies = record("studies")["result"]
for pmid, doi in [
    ("17404618", "10.1172/JCI30328"),
    ("25498145", "10.1016/j.molcel.2014.11.006"),
    ("28655748", "10.15252/embr.201643587"),
    ("27864321", "10.1083/jcb.201607039"),
]:
    assert doi in {item["value"] for item in studies[pmid]["articleids"] if item["idtype"] == "doi"}

print("Verified PLEKHM1 human reference and splice donor, both 5DPS fusion segments, and annotations.")
