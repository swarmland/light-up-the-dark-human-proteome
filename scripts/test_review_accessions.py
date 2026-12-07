import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_review_indexes import ROW, check_accessions


class AccessionChecks(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def record(self, gene, accession, taxon=9606, filename="identity.json"):
        directory = self.root / gene / "evidence"
        directory.mkdir(parents=True, exist_ok=True)
        data = {"primaryAccession": accession, "organism": {"taxonId": taxon}}
        (directory / filename).write_text(json.dumps(data))
        return directory.parent

    def test_primary_only_and_legacy_record(self):
        first = self.record("LGSN", "Q5TDP6", filename="uniprot.json")
        second = self.record("TOMT", "Q8WZ04")
        self.record("TOMT", "Q5TDP6", filename="comparator.json")
        check_accessions([first, second])

    def test_two_symbols_with_same_accession(self):
        first = self.record("TOMT", "Q8WZ04")
        alias = self.record("LRTOMT", "Q8WZ04")
        with self.assertRaisesRegex(ValueError, "Duplicate accession Q8WZ04: LRTOMT and TOMT"):
            check_accessions([first, alias])

    def test_nonhuman_record(self):
        dossier = self.record("Poc1b", "example", taxon=10090)
        with self.assertRaisesRegex(ValueError, "Poc1b.*9606"):
            check_accessions([dossier])


class ReviewRowChecks(unittest.TestCase):
    def test_mixed_case_symbol_requires_exact_directory_name(self):
        commit = "a" * 40
        tree = "b" * 40
        row = (
            f"| [C19orf12](dossiers/C19orf12/README.md) | "
            f"[{commit[:10]}](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/{commit}) | "
            f"`{tree}` |"
        )
        self.assertEqual(ROW.fullmatch(row)["gene"], "C19orf12")
        self.assertIsNone(ROW.fullmatch(row.replace("dossiers/C19orf12", "dossiers/C19ORF12")))
