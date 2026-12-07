"""Repeat the first ten dossier queries and report differences from saved evidence."""

import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
GENES = "FAM83H KPLCE KRTAP20-2 LGSN LRMDA ODAPH OTOGL RP1L1 TCHHL1 TMEM72".split()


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
                request = subprocess.run([
                    "curl", "-fsSL", "--retry", "2", "--max-time", "30", url, "-o", str(fresh)
                ], capture_output=True, text=True)
                if request.returncode:
                    results.append((name, "download failed: " + request.stderr.strip()))
                else:
                    results.append((name, compare(dossier / "evidence" / name, fresh)))
        complete = all(not result.startswith("download failed") for _, result in results)
        verified = complete and subprocess.run(
            [sys.executable, str(dossier / "verify.py"), work], stdout=sys.stderr
        ).returncode == 0
    return gene, results, verified


if __name__ == "__main__":
    failures = []
    with ThreadPoolExecutor(max_workers=2) as workers:
        for gene, results, verified in workers.map(check, GENES):
            for name, result in results:
                print(gene, name, result, sep="\t")
            print(gene, "verifier", "passed" if verified else "failed or incomplete", sep="\t", flush=True)
            if not verified:
                failures.append(gene)
    sys.exit(bool(failures))
