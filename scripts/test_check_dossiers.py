from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_dossiers import check_dossier


class EvidenceChecks(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        (self.folder / "evidence").mkdir()
        self.record = self.folder / "evidence" / "record.json"
        self.record.write_text("{}")
        (self.folder / "sources.tsv").write_text("record.json\thttps://example.org/record\n")
        (self.folder / "README.md").write_text("[Record](evidence/record.json)")

    def test_source_and_local_verifier(self):
        (self.folder / "verify.py").write_text(
            "from pathlib import Path\nimport sys\n"
            "assert (Path(sys.argv[1]) / 'record.json').is_file()\n"
            "Path('ran').touch()\n"
        )
        check_dossier(self.folder)
        self.assertTrue((self.folder / "ran").exists())

    def test_missing_snapshot(self):
        self.record.unlink()
        with self.assertRaisesRegex(ValueError, "missing or empty"):
            check_dossier(self.folder)

    def test_citation_missing_from_manifest(self):
        (self.folder / "README.md").write_text("[Other](evidence/other.json)")
        with self.assertRaisesRegex(ValueError, "missing from source manifest"):
            check_dossier(self.folder)
