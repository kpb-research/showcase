"""Offline guards against release-pin or source-map link drift."""
import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("verify_showcase", Path(__file__).resolve().parents[1] / "scripts" / "verify_showcase.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class SourceMapRegression(unittest.TestCase):
    def setUp(self):
        self.repo = "kpb-research/example"
        self.pin = "a" * 40
        self.snapshot = {"repositories": [{"repository": self.repo, "main_commit": self.pin}]}
        self.inventory = {"repositories": [{
            "repository": self.repo, "main_commit": self.pin,
            "source": [{"path": "engine.py", "symbols": ["compute"]}],
            "tests": ["test_engine.py"],
        }]}
        self.markdown = (
            f"| [engine.py](https://github.com/{self.repo}/blob/{self.pin}/engine.py) | `compute` |\n"
            f"[test](https://github.com/{self.repo}/blob/{self.pin}/test_engine.py)"
        )

    def check(self, inventory=None, markdown=None):
        return module.source_map_errors(
            self.snapshot,
            self.inventory if inventory is None else inventory,
            self.markdown if markdown is None else markdown,
        )

    def test_matching_map(self):
        self.assertEqual(self.check(), [])

    def test_pin_drift(self):
        bad = copy.deepcopy(self.inventory)
        bad["repositories"][0]["main_commit"] = "b" * 40
        self.assertIn("source map repository set or exact pin mismatch", self.check(bad))

    def test_missing_repository(self):
        self.assertIn("source map repository set or exact pin mismatch", self.check({"repositories": []}))

    def test_duplicate_repository(self):
        bad = copy.deepcopy(self.inventory)
        bad["repositories"].append(bad["repositories"][0])
        self.assertIn(f"duplicate repository: {self.repo}", self.check(bad))

    def test_missing_source_symbol(self):
        self.assertIn(f"source map missing linked entrypoints: {self.repo}/engine.py",
                      self.check(markdown=self.markdown.replace("compute", "other")))

    def test_missing_test_link(self):
        self.assertIn(f"source map missing linked test: {self.repo}/test_engine.py",
                      self.check(markdown=self.markdown.replace("test_engine.py", "other.py")))


if __name__ == "__main__":
    unittest.main()
