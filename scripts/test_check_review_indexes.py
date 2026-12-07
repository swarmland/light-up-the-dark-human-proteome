import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from check_review_indexes import check


class ReviewIndexChecks(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "--quiet")
        self.git("config", "user.name", "Reviewer")
        self.git("config", "user.email", "reviewer@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.first_revision = self.add_dossier("LGSN", "Q5TDP6")
        second_revision = self.add_dossier("TOMT", "Q8WZ04")
        self.first_index = self.root / "FIRST-TEN-REVIEW.md"
        self.second_index = self.root / "SECOND-TEN-REVIEW.md"
        self.first_index.write_text(self.row("LGSN", self.first_revision))
        self.second_index.write_text(self.row("TOMT", second_revision))

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def commit(self, message):
        self.git("add", "dossiers")
        self.git("commit", "--quiet", "-m", message)
        return self.git("rev-parse", "HEAD")

    def add_dossier(self, gene, accession):
        dossier = self.root / "dossiers" / gene
        evidence = dossier / "evidence"
        evidence.mkdir(parents=True)
        (dossier / "README.md").write_text(f"# {gene}\n")
        (evidence / "identity.json").write_text(json.dumps({
            "primaryAccession": accession, "organism": {"taxonId": 9606},
        }))
        return self.commit(f"Add {gene} evidence")

    def row(self, gene, revision):
        folder = f"dossiers/{gene}"
        tree = self.git("rev-parse", f"HEAD:{folder}")
        return (
            f"| [{gene}]({folder}/README.md) | "
            f"[{revision[:10]}](https://github.com/swarmland/"
            f"light-up-the-dark-human-proteome/commit/{revision}) | `{tree}` |\n"
        )

    def change_first_tree(self):
        (self.root / "dossiers/LGSN/README.md").write_text("# Updated evidence\n")
        self.commit("Update LGSN evidence")

    def test_accepts_unchanged_tree_from_earlier_source_revision(self):
        self.assertEqual(check(self.root), 2)

    def test_rejects_stale_checkout_tree(self):
        self.change_first_tree()
        with self.assertRaisesRegex(ValueError, "LGSN: tree mismatch at HEAD"):
            check(self.root)

    def test_rejects_current_tree_with_stale_source_revision(self):
        self.change_first_tree()
        self.first_index.write_text(self.row("LGSN", self.first_revision))
        with self.assertRaisesRegex(ValueError, f"LGSN: tree mismatch at {self.first_revision}"):
            check(self.root)

    def test_rejects_tree_id_as_source_commit(self):
        tree = self.git("rev-parse", f"{self.first_revision}^{{tree}}")
        self.first_index.write_text(self.row("LGSN", tree))
        with self.assertRaisesRegex(ValueError, f"LGSN: source revision {tree} is not a commit"):
            check(self.root)

    def test_rejects_tag_object_as_source_commit(self):
        self.git("-c", "tag.gpgSign=false", "tag", "-a", "review", self.first_revision, "-m", "Review")
        tag = self.git("rev-parse", "refs/tags/review")
        self.first_index.write_text(self.row("LGSN", tag))
        with self.assertRaisesRegex(ValueError, f"LGSN: source revision {tag} is not a commit"):
            check(self.root)

    def test_rejects_dossier_missing_from_indexes(self):
        self.second_index.write_text("# Review index\n")
        with self.assertRaisesRegex(ValueError, r"Dossier/index mismatch: \['TOMT'\]"):
            check(self.root)

    def test_rejects_duplicate_dossier_across_indexes(self):
        self.second_index.write_text(self.first_index.read_text() + self.second_index.read_text())
        with self.assertRaisesRegex(ValueError, "Duplicate review row for LGSN"):
            check(self.root)
