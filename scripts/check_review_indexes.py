"""Validate the aggregate milestone review tables against committed dossier trees."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(
    r"\| \[(?P<gene>[A-Z0-9-]+)\]\(dossiers/(?P=gene)/README\.md\) \| "
    r"\[(?P<label>[a-f0-9]+)\]\(https://github\.com/swarmland/"
    r"light-up-the-dark-human-proteome/commit/(?P<sha>[a-f0-9]{40})\) \| "
    r"`(?P<tree>[a-f0-9]{40})` \|"
)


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
            for ref in ("HEAD", row["sha"]):
                tree = subprocess.check_output(
                    ["git", "rev-parse", "--verify", f"{ref}:dossiers/{gene}"],
                    cwd=root, text=True,
                ).strip()
                if tree != row["tree"]:
                    raise ValueError(f"{gene}: tree mismatch at {ref}")
    dossiers = {p.parent.name for p in (root / "dossiers").glob("*/README.md")}
    if dossiers != seen:
        raise ValueError(f"Dossier/index mismatch: {sorted(dossiers ^ seen)}")
    return len(seen)


if __name__ == "__main__":
    try:
        print(f"Verified {check(ROOT)} dossier trees and source revision links.")
    except (ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
