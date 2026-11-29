"""Static integrity checks; these do not validate analysis quality."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "storyscope"


class PackageTests(unittest.TestCase):
    def test_plugin_manifest(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(plugin["name"], "storyscope")
        self.assertRegex(plugin["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(plugin["license"], "Apache-2.0")
        self.assertTrue(plugin["description"])
        self.assertTrue(plugin["author"]["name"])

    def test_marketplace_resolves_plugin(self):
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(marketplace["name"], "ytang07-storyscope")
        self.assertTrue(marketplace["owner"]["name"])
        self.assertEqual(len(marketplace["plugins"]), 1)
        entry = marketplace["plugins"][0]
        self.assertEqual(entry["source"], "./")
        source = (ROOT / entry["source"]).resolve()
        self.assertEqual(source, ROOT)
        plugin = json.loads((source / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(entry["name"], plugin["name"])
        self.assertTrue((source / "skills/storyscope/SKILL.md").is_file())

    def test_one_skill_in_standard_layout(self):
        skills = sorted(path.parent.name for path in (ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(skills, ["storyscope"])
        self.assertFalse((ROOT / "storyscope").exists())

    def test_documented_installation_names_match(self):
        readme = (ROOT / "README.md").read_text()
        self.assertIn("storyscope@ytang07-storyscope", readme)
        self.assertIn("/storyscope:storyscope", readme)
        self.assertIn("cp -R skills/storyscope ~/.claude/skills/storyscope", readme)
        self.assertIn("### Install through GitHub", readme)
        self.assertNotIn("after this version is published", readme)
        self.assertNotIn("storyscope-skill/storyscope", readme)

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
