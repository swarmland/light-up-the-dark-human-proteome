from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from report_dossier_reviews import audit_dossier, dossier_names, git


class ReviewReadinessChecks(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        git(self.root, "init", "--quiet")
        git(self.root, "config", "user.name", "Reviewer")
        git(self.root, "config", "user.email", "reviewer@example.invalid")
        git(self.root, "config", "commit.gpgsign", "false")
        self.dossier = self.root / "dossiers" / "KRTAP20-2"
        self.dossier.mkdir(parents=True)
        self.readme = self.dossier / "README.md"
        self.evidence = self.dossier / "source.txt"
        self.evidence.write_text("Initial source\n")
        self.content = "# KRTAP20-2\n\nOriginal scientific observation.\n\n"
        self.header = "| Reviewer | Revision | Date | Findings |\n| --- | --- | --- | --- |\n"
        self.readme.write_text(self.content + self.header + "| | | | |\n")
        self.source = self.commit()

    def commit(self):
        git(self.root, "add", ".")
        git(self.root, "commit", "--quiet", "-m", "Update review fixture")
        return git(self.root, "rev-parse", "HEAD").strip()

    def row(self, name, dated="2026-12-07", source=None):
        source = source or self.source
        link = f"https://github.com/swarmland/light-up-the-dark-human-proteome/commit/{source}"
        return f"| {name} | [{source[:10]}]({link}) | {dated} | Verified source and claim. |\n"

    def run_audit(self):
        return audit_dossier(self.root, "HEAD", "KRTAP20-2")

    def test_review_table_only_changes_preserve_coverage_and_deduplicate_names(self):
        self.readme.write_text(self.content + self.header + self.row("Alice, author review")
                               + self.row("ALICE, author re-review") + self.row("Bob"))
        self.commit()
        self.assertEqual(self.run_audit(), ({"alice", "bob"}, 0, 0, 0, False))

    def test_changed_evidence_is_outside_the_reviewed_scope(self):
        self.readme.write_text(self.content + self.header + self.row("Alice"))
        self.evidence.write_text("Additional source\n")
        self.commit()
        self.assertEqual(self.run_audit(), (set(), 1, 0, 0, False))

    def test_changed_claim_is_outside_scope_with_date_first_layout(self):
        header = "| Reviewer | Date | Revision | Findings |\n| --- | --- | --- | --- |\n"
        row = self.row("Alice").split("|")
        row[2], row[3] = row[3], row[2]
        self.readme.write_text(self.content.replace("Original", "Revised") + header + "|".join(row))
        self.commit()
        self.assertEqual(self.run_audit(), (set(), 1, 0, 0, False))

    def test_malformed_date_and_non_commit_link_are_invalid(self):
        tree = git(self.root, "rev-parse", "HEAD^{tree}").strip()
        self.readme.write_text(self.content + self.header + self.row("Alice", dated="2026-02-31")
                               + self.row("Bob", source=tree))
        self.commit()
        self.assertEqual(self.run_audit(), (set(), 0, 2, 0, False))

    def test_missing_source_commit_is_reported_separately(self):
        self.readme.write_text(self.content + self.header + self.row("Alice", source="a" * 40))
        self.commit()
        self.assertEqual(self.run_audit(), (set(), 0, 0, 1, False))

    def test_discovery_reads_only_the_chosen_committed_index(self):
        tree = git(self.root, "rev-parse", "HEAD:dossiers/KRTAP20-2").strip()
        url = f"https://github.com/swarmland/light-up-the-dark-human-proteome/commit/{self.source}"
        index = self.root / "FIRST-TEN-REVIEW.md"
        index.write_text(
            f"| [KRTAP20-2](dossiers/KRTAP20-2/README.md) | "
            f"[{self.source[:10]}]({url}) | `{tree}` |\n"
        )
        self.commit()
        index.write_text("# Unsaved index")
        self.assertEqual(dossier_names(self.root, "HEAD", index.name), ["KRTAP20-2"])
        self.assertEqual(dossier_names(self.root, "HEAD", None), ["KRTAP20-2"])
