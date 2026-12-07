"""Repeat the first ten dossier queries and report differences from saved evidence."""

import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
GENES = "PCARE PRCD BAIAP2L2 GRIFIN FAM161A EYS STRC CNFN UPK3B NYX".split()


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
                command = ["curl", "-fsSL", "--retry", "2", "--max-time", "35"]
                if gene == "STRC":
                    command += ["-H", "Accept: application/json"]
                if name == "archive-coverage.json":
                    archive = Path(work) / "fragments.tar"
                    command += ["--max-filesize", "4501504", "--range", "2252653568-2257155071"]
                    request = subprocess.run(command + [url, "-o", str(archive)], capture_output=True, text=True)
                    if request.returncode == 0:
                        with fresh.open("w") as output:
                            request = subprocess.run(
                                [sys.executable, str(dossier / "extract_fragments.py"), str(archive)],
                                stdout=output, stderr=subprocess.PIPE, text=True
                            )
                else:
                    request = subprocess.run(command + [url, "-o", str(fresh)], capture_output=True, text=True)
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
