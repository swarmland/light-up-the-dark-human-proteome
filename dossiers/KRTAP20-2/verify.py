"""Check dossier values against a directory of downloaded source responses."""

import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

root = Path(sys.argv[1])


def record(name):
    return json.loads((root / (name + ".json")).read_text())


identity = record("identity")
model, = record("model")
sequence = identity["sequence"]["value"]
refseq = (root / "refseq.fa").read_text().splitlines()
assert "NP_853647.1" in refseq[0]
assert identity["primaryAccession"] == "Q3LI61"
assert identity["entryAudit"]["sequenceVersion"] == 1
assert len(sequence) == 65 and sequence == model["sequence"] == "".join(refseq[1:])
assert (model["entryId"], model["latestVersion"], model["globalMetricValue"]) == (
    "AF-Q3LI61-F1", 6, 44.78
)

matches = set()
for entry in record("domains")["results"]:
    metadata = entry["metadata"]
    for location in entry["proteins"][0]["entry_protein_locations"]:
        for fragment in location["fragments"]:
            matches.add((metadata["accession"], metadata["type"], fragment["start"], fragment["end"]))
assert matches == {("IPR021743", "family", 1, 59), ("IPR052878", "family", 27, 65)}

atlas = record("atlas")
assert atlas["Ensembl"] == "ENSG00000184032"
assert atlas["RNA tissue specificity"] == "Tissue enriched"
assert atlas["RNA tissue specific nTPM"]["skin 1"] == "1.6"
partners = record("partners")
assert len(partners) == 10 and all(row["escore"] == 0 for row in partners)
top = max(partners, key=lambda row: row["score"])
assert (top["preferredName_B"], top["score"]) == ("KRTAP7-1", 0.958)

hair_root = (root / "hair-root-cdna.gb").read_text()
assert re.search(r"^VERSION\s+AB096957\.1\s*$", hair_root, re.MULTILINE)
assert '/db_xref="taxon:9606"' in hair_root
assert '/tissue_type="hair roots"' in hair_root and '/gene="KRTAP20-2"' in hair_root
assert '/protein_id="BAE46372.1"' in hair_root
translation = re.search(r'/translation="([^"]+)"', hair_root)
assert translation and "".join(translation.group(1).split()) == sequence, "Hair-root cDNA translation"

follicle_study, = ElementTree.parse(root / "follicle-study.xml").findall("./PubmedArticle")
assert follicle_study.findtext("./MedlineCitation/PMID") == "12359730"
assert follicle_study.findtext("./PubmedData/ArticleIdList/ArticleId[@IdType='doi']") == "10.1074/jbc.M206422200"
print("Verified canonical sequence, hair-root cDNA, model confidence, family boundaries, expression and associations.")
