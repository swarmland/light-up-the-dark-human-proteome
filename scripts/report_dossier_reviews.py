"""Report which committed dossier contents the recorded review rows cover."""

import argparse
from datetime import date
from pathlib import Path
import re
import subprocess
import sys

from check_review_indexes import ROW

ROOT = Path(__file__).resolve().parents[1]
METADATA = ("Reviewer", "Date", "Revision")
COMMIT_LINK = re.compile(
    r"\[[^\]]+\]\(https://github\.com/swarmland/light-up-the-dark-human-proteome/"
    r"commit/([a-f0-9]{40})\)"
)


def git(root, *args):
    return subprocess.run(
        ["git", *args], cwd=root, capture_output=True, text=True, check=True,
    ).stdout


def split_review(document):
    lines = document.splitlines(keepends=True)
    table = []
    start = 0
    for end, line in enumerate(lines + [""], 1):
        line = line.strip()
        if line.startswith("|") and line.endswith("|"):
            if not table:
                start = end - 1
            table.append([cell.strip() for cell in re.split(r"(?<!\\)\|", line[1:-1])])
        elif table:
            if set(METADATA) <= set(table[0]):
                content = "".join(lines[:start] + lines[end - 1:]).rstrip()
                return content, table
            table = []
    return document.rstrip(), []


def audit_dossier(root, revision, gene):
    folder = f"dossiers/{gene}"
    readme = f"{folder}/README.md"
    content, table = split_review(git(root, "show", f"{revision}:{readme}"))
    reviewers = set()
    earlier = invalid = unavailable = 0
    if not table:
        return reviewers, earlier, invalid, unavailable, True

    if len(table) < 2 or len(set(table[0])) != len(table[0]) or (
        len(table[1]) != len(table[0])
        or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in table[1])
    ):
        return reviewers, earlier, 1, unavailable, False
    header, _, *rows = table
    reviewer, dated, source = (header.index(column) for column in METADATA)
    for row in rows:
        if not any(row):
            continue
        try:
            if len(row) != len(header) or not row[reviewer] or not any(
                value for column, value in enumerate(row) if header[column] not in METADATA
            ):
                raise ValueError("Incomplete review row")
            if date.fromisoformat(row[dated]).isoformat() != row[dated]:
                raise ValueError("Expected an ISO date")
            match = COMMIT_LINK.fullmatch(row[source])
            if not match:
                raise ValueError("Expected a full source commit link")
        except ValueError:
            invalid += 1
            continue
        supplied = match[1]
        try:
            object_type = git(root, "cat-file", "-t", supplied).strip()
        except subprocess.CalledProcessError:
            unavailable += 1
            continue
        if object_type != "commit":
            invalid += 1
            continue
        try:
            old_content, _ = split_review(git(root, "show", f"{supplied}:{readme}"))
        except subprocess.CalledProcessError:
            invalid += 1
            continue
        changed_files = git(
            root, "diff", "--name-only", supplied, revision, "--", folder, f":(exclude){readme}",
        )
        if changed_files or old_content != content:
            earlier += 1
            continue
        name = " ".join(row[reviewer].casefold().split())
        name = re.sub(r", author (?:self-|re-)?review$", "", name)
        reviewers.add(name)
    return reviewers, earlier, invalid, unavailable, False


def dossier_names(root, revision, index):
    if not index:
        paths = git(root, "ls-tree", "-r", "--name-only", revision, "--", "dossiers/")
        return [match[1] for path in paths.splitlines()
                if (match := re.fullmatch(r"dossiers/([A-Za-z0-9-]+)/README\.md", path))]
    if not re.fullmatch(r"[A-Z]+-TEN-REVIEW\.md", index):
        raise ValueError(f"Expected a milestone review index filename: {index}")
    names = []
    for line in git(root, "show", f"{revision}:{index}").splitlines():
        if line.startswith("| ["):
            row = ROW.fullmatch(line)
            if not row or row["gene"] in names:
                raise ValueError(f"Invalid or duplicate row in {index}: {line}")
            names.append(row["gene"])
    return names


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default="HEAD", help="Commit or ref to audit (default HEAD)")
    parser.add_argument("--index", help="Limit the audit to the given milestone index filename")
    args = parser.parse_args()
    try:
        revision = git(ROOT, "rev-parse", "--verify", "--end-of-options",
                       f"{args.revision}^{{commit}}").strip()
        names = dossier_names(ROOT, revision, args.index)
        if not names:
            raise ValueError("The selected commit and index contain no dossiers")
        print(f"Revision: {revision}")
        print("Dossier\tCurrent names\tEarlier rows\tInvalid rows\tUnavailable commits\tMissing table")
        ready = 0
        for gene in names:
            reviewers, earlier, invalid, unavailable, missing = audit_dossier(ROOT, revision, gene)
            ready += len(reviewers) >= 2
            print(f"{gene}\t{len(reviewers)}\t{earlier}\t{invalid}\t{unavailable}\t{int(missing)}")
        print(f"{ready} of {len(names)} dossiers have two current recorded reviewer names.")
        print("Confirm whether the recorded reviewer names represent distinct people in Swarmland.")
    except (ValueError, subprocess.CalledProcessError) as error:
        sys.exit(error)


if __name__ == "__main__":
    main()
