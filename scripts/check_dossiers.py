"""Check source manifests, cited snapshots and dossier-specific assertions offline."""

import csv
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit


def check_dossier(directory):
    report = (directory / "README.md").read_text()
    manifest = directory / "sources.tsv"
    evidence = directory / "evidence"
    listed = set()
    with manifest.open(newline="") as stream:
        for number, fields in enumerate(csv.reader(stream, delimiter="\t"), start=1):
            if len(fields) != 2:
                raise ValueError(f"{manifest}:{number}: expected filename and source URL")
            filename, url = fields
            if not filename or Path(filename).name != filename or filename in listed:
                raise ValueError(f"{manifest}:{number}: invalid or duplicate filename {filename!r}")
            source = urlsplit(url)
            if source.scheme not in {"https", "http"} or not source.hostname:
                raise ValueError(f"{manifest}:{number}: invalid source URL")
            snapshot = evidence / filename
            if not snapshot.is_file() or snapshot.stat().st_size == 0:
                raise ValueError(f"{snapshot}: missing or empty source response")
            if snapshot.suffix == ".json":
                json.loads(snapshot.read_bytes())
            listed.add(filename)
    if not listed:
        raise ValueError(f"{manifest}: no source records")
    for filename in re.findall(r"\]\(evidence/([^()#]+)\)", report):
        if filename not in listed:
            raise ValueError(f"{directory}: cited snapshot {filename} missing from source manifest")
    verifier = directory / "verify.py"
    if verifier.exists():
        subprocess.run([sys.executable, "verify.py", "evidence"], cwd=directory, check=True)
    print(f"{directory.name}: checked {len(listed)} source records", flush=True)


def check_template(path):
    content = path.read_text()
    for category in ("Structure", "Domain", "Expression", "Interaction"):
        if f"| {category} |" not in content:
            raise ValueError(f"{path}: missing {category} evidence row")
    if "## Review" not in content:
        raise ValueError(f"{path}: missing review section")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    for folder in sorted((root / "dossiers").glob("*/")):
        check_dossier(folder)
    template = root / "templates" / "protein-dossier.md"
    if template.exists():
        check_template(template)
