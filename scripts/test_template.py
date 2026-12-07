from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_dossiers import check_template

TEMPLATE = Path(__file__).resolve().parents[1] / "templates" / "protein-dossier.md"


class TemplateChecks(unittest.TestCase):
    def test_published_template(self):
        check_template(TEMPLATE)

    def test_incomplete_templates(self):
        content = TEMPLATE.read_text()
        last_row = "| | | | | |"
        variants = {
            field: content.replace(f"| {field} |", "| |")
            for field in ("Sequence version", "Exact source", "Exact query or command", "Revision checked")
        }
        variants["missing reviewer"] = content.rstrip().removesuffix(last_row)
        variants["pre-filled reviewer"] = content.rstrip().removesuffix(last_row) + "| Alice | | | | |"
        variants["missing domain"] = content.replace("| Domain |", "| |")
        with TemporaryDirectory() as temp:
            path = Path(temp) / "template.md"
            for case, variant in variants.items():
                with self.subTest(case=case):
                    path.write_text(variant)
                    with self.assertRaises(ValueError):
                        check_template(path)
