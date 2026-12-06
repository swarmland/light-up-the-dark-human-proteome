"""Compare LGSN dossier claims with the responses named in sources.tsv."""

import json
from pathlib import Path
import sys
from xml.etree import ElementTree

root = Path(sys.argv[1])


def read(name):
    return json.loads((root / (name + ".json")).read_text())


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label}: expected {expected!r}, found {actual!r}")


identity = read("uniprot")
check("canonical accession", identity["primaryAccession"], "Q5TDP6")
check("taxon", identity["organism"]["taxonId"], 9606)
check("gene symbol", identity["genes"][0]["geneName"]["value"], "LGSN")
check("entry version", identity["entryAudit"]["entryVersion"], 148)
check("sequence version", identity["entryAudit"]["sequenceVersion"], 1)
sequence = identity["sequence"]["value"]
check("canonical length", len(sequence), 509)

refseq = {}
for entry in (root / "isoforms.fa").read_text().strip().split(">")[1:]:
    header, *lines = entry.splitlines()
    refseq[header.split()[0]] = "".join(lines)
check("RefSeq accessions", set(refseq), {"NP_057655.2", "NP_001137412.1"})
check("RefSeq canonical chain", refseq["NP_057655.2"], sequence)
features = {f.get("featureId"): f for f in identity["features"]}
replace = features["VSP_036482"]
truncate = features["VSP_036483"]
for feature, expected in ((replace, (177, 208)), (truncate, (209, 509))):
    bounds = tuple(feature["location"][side]["value"] for side in ("start", "end"))
    check("alternative sequence interval", bounds, expected)
tail, = replace["alternativeSequence"]["alternativeSequences"]
check("replaced canonical segment", replace["alternativeSequence"]["originalSequence"], sequence[176:208])
check("alternative tail length", len(tail), 32)
check("isoform b reconstructed sequence", refseq["NP_001137412.1"], sequence[:176] + tail)
check("residue 177 diverges", tail[0] != sequence[176], True)

model, = [m for m in read("alphafold") if m["entryId"] == "AF-Q5TDP6-F1"]
check("modeled sequence", model["sequence"], sequence)
check("model version", model["latestVersion"], 6)
check("model coverage", (model["uniprotStart"], model["uniprotEnd"]), (1, 509))
check("mean pLDDT", model["globalMetricValue"], 77.5)

domains = {entry["metadata"]["accession"]: entry for entry in read("domains")["results"]}
for accession, interval in (("IPR008147", (83, 177)), ("IPR008146", (181, 509))):
    protein, = [p for p in domains[accession]["proteins"] if p["accession"].upper() == "Q5TDP6"]
    intervals = [
        (fragment["start"], fragment["end"])
        for match in protein["entry_protein_locations"]
        for fragment in match["fragments"]
    ]
    check(accession, intervals, [interval])

atlas = read("atlas")
check("HPA gene", atlas["Ensembl"], "ENSG00000146166")
for tissue, value in (("liver", "3.5"), ("kidney", "1.8"), ("placenta", "1.0")):
    check(f"{tissue} nTPM", atlas["RNA tissue specific nTPM"][tissue], value)

partners = read("interactions")
check("number of partners", len(partners), 5)
top = max(partners, key=lambda row: row["score"])
check("STRING query protein", top["stringId_A"], "9606.ENSP00000359691")
check("top partner", top["stringId_B"], "9606.ENSP00000307900")
check("partner symbol", top["preferredName_B"], "GLUL")
for channel, value in (("score", 0.932), ("tscore", 0.932), ("escore", 0)):
    check(f"GLUL {channel}", top[channel], value)

studies = ElementTree.parse(root / "lens-studies.xml")
pmids = sorted(p.text for p in studies.findall("./PubmedArticle/MedlineCitation/PMID"))
check("study identifiers", pmids, ["12107413", "17010935"])
print("Verified LGSN identity, model, domains, tissue RNA, interaction scores and study identifiers.")
