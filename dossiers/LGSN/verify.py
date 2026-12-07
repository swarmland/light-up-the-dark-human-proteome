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

em_map = read("map")
entry = read("entry")
entity = read("entity")
assembly = read("assembly")
identifiers = entry["rcsb_entry_container_identifiers"]
check("PDB entry", identifiers["entry_id"], "2J9I")
check("PDB map link", identifiers["emdb_ids"], ["EMD-1290"])
check("PDB primary paper", identifiers["pubmed_id"], 17161372)
check("EMDB accession", em_map["emdb_id"], "EMD-1290")
map_links = em_map["crossreferences"]["pdb_list"]["pdb_reference"]
check("EMDB fitted model", [r["pdb_id"].upper() for r in map_links], ["2J9I"])
sample, = em_map["sample"]["macromolecule_list"]["macromolecule"]
check("map source taxon", int(sample["natural_source"]["organism"]["ncbi"]), 10090)
check("entity source taxon", entity["rcsb_entity_source_organism"][0]["ncbi_taxonomy_id"], 10090)
determination, = em_map["structure_determination_list"]["structure_determination"]
processing, = determination["image_processing"]
reconstruction = processing["final_reconstruction"]
check("map resolution", float(reconstruction["resolution"]["valueOf_"]), 17.0)
check("map cutoff", reconstruction["resolution_method"], "FSC 0.5 CUT-OFF")
pdb_reconstruction, = entry["em_3d_reconstruction"]
check("PDB map resolution", pdb_reconstruction["resolution"], 17.0)
check("fitted homology model", "HOMOLOGY MODEL" in pdb_reconstruction["details"].upper(), True)
check("modeled mouse chain length", entity["entity_poly"]["rcsb_sample_sequence_length"], 421)
check("assembly subunits", assembly["pdbx_struct_assembly"]["oligomeric_count"], 12)
check("assembly polymer instances", assembly["rcsb_assembly_info"]["polymer_entity_instance_count"], 12)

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

filament_study = ElementTree.parse(root / "filament-study.xml")
study, = filament_study.findall("./PubmedArticle")
check("filament study PMID", study.findtext("./MedlineCitation/PMID"), "18178558")
check(
    "filament study DOI",
    study.findtext("./PubmedData/ArticleIdList/ArticleId[@IdType='doi']"),
    "10.1074/jbc.M709144200",
)
print("Verified LGSN identity, isoforms, human model, mouse structure, domains, expression, associations and primary citations.")
