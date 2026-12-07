"""Validate the aggregate milestone review tables against committed dossier trees."""
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(
    r"\| \[(?P<gene>[A-Za-z0-9-]+)\]\(dossiers/(?P=gene)/README\.md\) \| "
    r"\[(?P<label>[a-f0-9]+)\]\(https://github\.com/swarmland/"
    r"light-up-the-dark-human-proteome/commit/(?P<sha>[a-f0-9]{40})\) \| "
    r"`(?P<tree>[a-f0-9]{40})` \|"
)


def check_accessions(dossiers):
    owners = {}
    for dossier in sorted(dossiers):
        evidence = dossier / "evidence"
        records = [evidence / name for name in ("identity.json", "uniprot.json")
                   if (evidence / name).is_file()]
        if len(records) != 1:
            raise ValueError(f"{dossier.name}: expected one primary UniProt identity record")
        record = json.loads(records[0].read_text())
        if record.get("organism", {}).get("taxonId") != 9606:
            raise ValueError(f"{dossier.name}: primary record must identify human taxonomy 9606")
        accession = record.get("primaryAccession")
        if not isinstance(accession, str) or not accession.strip():
            raise ValueError(f"{dossier.name}: missing primary UniProt accession")
        if accession in owners:
            raise ValueError(f"Duplicate accession {accession}: {owners[accession]} and {dossier.name}")
        owners[accession] = dossier.name


def check(root):
    seen = set()
    indexes = sorted(root.glob("*-TEN-REVIEW.md"))
    if not indexes:
        raise ValueError("Missing milestone review index")
    for index in indexes:
        for number, line in enumerate(index.read_text().splitlines(), 1):
            if not line.startswith("| ["):
                continue
            row = ROW.fullmatch(line)
            if not row or not row["sha"].startswith(row["label"]):
                raise ValueError(f"{index.name}:{number}: invalid review row")
            gene = row["gene"]
            if gene in seen:
                raise ValueError(f"Duplicate review row for {gene}")
            seen.add(gene)
            source_revision = row["sha"]
            source_object = subprocess.run(
                ["git", "cat-file", "-t", source_revision],
                cwd=root, capture_output=True, text=True,
            )
            if source_object.returncode or source_object.stdout.strip() != "commit":
                raise ValueError(f"{gene}: source revision {source_revision} is not a commit")
            for ref in ("HEAD", source_revision):
                tree = subprocess.check_output(
                    ["git", "rev-parse", "--verify", f"{ref}:dossiers/{gene}"],
                    cwd=root, text=True,
                ).strip()
                if tree != row["tree"]:
                    raise ValueError(f"{gene}: tree mismatch at {ref}")
    dossiers = {p.parent.name for p in (root / "dossiers").glob("*/README.md")}
    if dossiers != seen:
        raise ValueError(f"Dossier/index mismatch: {sorted(dossiers ^ seen)}")
    check_accessions(root / "dossiers" / gene for gene in seen)
    return len(seen)


if __name__ == "__main__":
    try:
        print(f"Verified {check(ROOT)} unique human accessions, dossier trees and source revision links.")
    except (ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
