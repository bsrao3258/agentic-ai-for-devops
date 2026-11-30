"""Tests use temporary directories and never modify the real repository."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from repo_inspector import build_report, render_markdown


class InspectorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_finds_missing_module_readme(self):
        (self.root / "01-python").mkdir()
        report = build_report(self.root)
        self.assertTrue(any(x["rule"] == "module-readme"
                            for x in report["findings"]))

    def test_accepts_existing_relative_link(self):
        (self.root / "guide.md").write_text("# Guide", encoding="utf-8")
        (self.root / "README.md").write_text("[Guide](guide.md)", encoding="utf-8")
        report = build_report(self.root)
        self.assertFalse(any(x["rule"] == "local-link"
                             for x in report["findings"]))

    def test_detects_broken_relative_link(self):
        (self.root / "README.md").write_text(
            "[Missing](docs/not-here.md)", encoding="utf-8")
        report = build_report(self.root)
        self.assertTrue(any(x["rule"] == "local-link"
                            for x in report["findings"]))

    def test_counts_python_and_test_files(self):
        tests = self.root / "tests"
        tests.mkdir()
        (self.root / "main.py").write_text("pass", encoding="utf-8")
        (tests / "test_main.py").write_text("pass", encoding="utf-8")
        report = build_report(self.root)
        self.assertEqual(report["inventory"]["python_files"], 2)
        self.assertEqual(report["inventory"]["test_files"], 1)

    def test_renders_markdown_report(self):
        rendered = render_markdown(build_report(self.root))
        self.assertIn("# Repository Intelligence Report", rendered)
        self.assertIn("## Inventory", rendered)
        self.assertIn("## Findings", rendered)


if __name__ == "__main__":
    unittest.main()
