"""Regression cases for public reviewer navigation; no network."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "verify_showcase", Path(__file__).resolve().parents[1] / "scripts" / "verify_showcase.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class LinkRegression(unittest.TestCase):
    def check(self, source, expected, destination="# 28 December 2026 · Live AI pilot evidence\n"):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "README.md").write_text(source)
            (root / "detail.md").write_text(destination)
            self.assertEqual([e[2] for e in module.document_link_errors(root)], expected)

    def test_prior_dated_anchor_is_preserved(self):
        self.check("[Read](detail.md#28-december-2026--live-ai-pilot-evidence)", [])

    def test_anchor_regression(self):
        self.check("[Read](detail.md#old-heading)", ["missing Markdown heading anchor"])

    def test_same_page_anchor(self):
        self.check("# Hello now\n[Read](#hello-now)", [])

    def test_missing_path(self):
        self.check("[Read](absent.md)", ["missing local target"])

    def test_outside_path(self):
        self.check("[Read](../outside.md)", ["local target outside repository"])

    def test_truncated_https_target(self):
        self.check("[Evidence](https://gi)", ["malformed HTTP(S) target"])

    def test_well_formed_external_and_duplicate_headings(self):
        self.check("[Evidence](https://github.com/example/repo) [Again](detail.md#title-1)", [],
                   "# Title\n# Title\n")


if __name__ == "__main__":
    unittest.main()
