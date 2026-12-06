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
    lines = path.read_text().splitlines()
    tables = []
    rows = []
    for line in lines + [""]:
        line = line.strip()
        if line.startswith("|") and line.endswith("|"):
            rows.append([cell.strip() for cell in line[1:-1].split("|")])
        elif rows:
            tables.append(rows)
            rows = []

    required = [
        ("Organism", "Gene identifier", "Canonical UniProt accession and record link",
         "Sequence version", "Isoform studied"),
        ("Category", "Observation or claim", "Exact source", "Experimental or predicted",
         "Search log ID", "Limitations"),
        ("Search ID", "Database and release if available", "Exact query or command",
         "Retrieved at (UTC)", "Outcome and saved evidence"),
        ("Reviewer identity", "Date (UTC)", "Revision checked", "Records and claims verified",
         "Discrepancies and disposition"),
    ]
    for columns in required:
        table = next((t for t in tables if set(columns) <= set(t[0])), None)
        if table is None:
            raise ValueError(f"{path}: missing required columns in {columns[0]} table")
        header, *body = table
        if not body or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in body[0]):
            raise ValueError(f"{path}: missing Markdown table separator")
        if any(len(row) != len(header) for row in body):
            raise ValueError(f"{path}: inconsistent row width in {columns[0]} table")
        data = body[1:]
        if "Category" in header:
            categories = {row[header.index("Category")] for row in data}
            if not {"Structure", "Domain", "Expression", "Interaction"} <= categories:
                raise ValueError(f"{path}: missing evidence category")
        if "Reviewer identity" in header and (len(data) < 2 or any(any(row) for row in data)):
            raise ValueError(f"{path}: expected at least two blank reviewer rows")
    if "## Review" not in lines:
        raise ValueError(f"{path}: missing review section")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    for folder in sorted((root / "dossiers").glob("*/")):
        check_dossier(folder)
    template = root / "templates" / "protein-dossier.md"
    if template.exists():
        check_template(template)
