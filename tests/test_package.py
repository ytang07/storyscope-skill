"""Static integrity checks; these do not validate analysis quality."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "storyscope"


class PackageTests(unittest.TestCase):
    def test_skill_metadata(self):
        text = (SKILL / "SKILL.md").read_text()
        self.assertTrue(text.startswith("---\nname: storyscope\n"))
        self.assertIn("description:", text.split("---", 2)[1])

    def test_reference_links_resolve(self):
        text = (SKILL / "SKILL.md").read_text()
        refs = set(re.findall(r"references/[a-z-]+\.md", text))
        self.assertEqual(len(refs), 4)
        for ref in refs:
            with self.subTest(ref=ref):
                self.assertTrue((SKILL / ref).is_file())
                self.assertTrue((SKILL / ref).read_text().strip())

    def test_thirty_distinct_features(self):
        text = (SKILL / "references/core-features.md").read_text()
        ids = re.findall(r"^\| (SS\d{2}) \|", text, re.MULTILINE)
        self.assertEqual(ids, [f"SS{i:02}" for i in range(1, 31)])

    def test_guardrails_present(self):
        text = (SKILL / "SKILL.md").read_text()
        for phrase in (
            "insufficient_text", "not_applicable", "authorship_verdict",
            "Obtain permission before sending private manuscripts",
            "Do not silently rewrite", "Do not count traits",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_no_research_artifacts_redistributed(self):
        for path in ROOT.rglob("*"):
            if path.is_file() and ".git" not in path.parts:
                self.assertNotIn(path.suffix.lower(), {".pdf", ".pkl", ".pt", ".bin"})


if __name__ == "__main__":
    unittest.main()
