"""Repeat indexed milestone dossier queries and report differences from saved evidence."""

import argparse
import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from check_review_indexes import ROW, check as check_indexes

ROOT = Path(__file__).resolve().parents[1]



def compare(saved, fresh):
    if saved.read_bytes() == fresh.read_bytes():
        return "identical"
    if saved.suffix == ".json" and json.loads(saved.read_bytes()) == json.loads(fresh.read_bytes()):
        return "equivalent JSON"
    if saved.suffix == ".fa" and saved.read_bytes().strip() == fresh.read_bytes().strip():
        return "outer whitespace only"
    return "content differs"


def check(gene):
    dossier = ROOT / "dossiers" / gene
    results = []
    with TemporaryDirectory() as work:
        with (dossier / "sources.tsv").open() as manifest:
            for name, url in csv.reader(manifest, delimiter="\t"):
                fresh = Path(work) / name
                command = ["curl", "-fsSL", "--retry", "2", "--max-time", "30"]
                if gene == "STRC":
                    command.extend(["-H", "Accept: application/json"])
                archive = gene == "EYS" and name == "archive-coverage.json"
                destination = Path(work) / "eys.tar" if archive else fresh
                if archive:
                    command.extend(["--range", "2252653568-2257155071", "--max-filesize", "4501504"])
                try:
                    subprocess.run(command + [url, "-o", str(destination)], check=True,
                                   capture_output=True, text=True)
                    if archive:
                        with fresh.open("w") as output:
                            subprocess.run([sys.executable, str(dossier / "extract_fragments.py"),
                                            str(destination)], stdout=output, check=True,
                                           stderr=subprocess.PIPE, text=True)
                    result = compare(dossier / "evidence" / name, fresh)
                except subprocess.CalledProcessError as error:
                    result = "request or extraction failed: " + error.stderr.strip()
                except ValueError as error:
                    result = "invalid response: " + str(error)
                results.append((name, result))
        complete = all(not result.startswith(("request or extraction failed", "invalid response")) for _, result in results)
        verified = complete and subprocess.run(
            [sys.executable, str(dossier / "verify.py"), work], stdout=sys.stderr
        ).returncode == 0
    return gene, results, verified


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", choices=sorted(p.name for p in ROOT.glob("*-TEN-REVIEW.md")),
                        default="FIRST-TEN-REVIEW.md")
    index = ROOT / parser.parse_args().index
    check_indexes(ROOT)
    genes = [row["gene"] for line in index.read_text().splitlines() if (row := ROW.fullmatch(line))]
    failures = []
    with ThreadPoolExecutor(max_workers=2) as workers:
        for gene, results, verified in workers.map(check, genes):
            for name, result in results:
                print(gene, name, result, sep="\t")
            print(gene, "verifier", "passed" if verified else "failed or incomplete", sep="\t", flush=True)
            if not verified:
                failures.append(gene)
    sys.exit(bool(failures))
