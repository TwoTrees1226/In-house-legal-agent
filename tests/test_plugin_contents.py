import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
ALLOWED = {".claude-plugin", "skills", "LICENSE", "NOTICE.md"}
ANSWER_KEYS = {"evals", "tests", "docs"}


class PluginContentsTest(unittest.TestCase):
    def test_plugin_root_holds_only_what_ships(self):
        present = {p.name for p in PLUGIN.iterdir() if p.name not in {"__pycache__", ".DS_Store"}}
        self.assertEqual(present - ALLOWED, set())

    def test_no_answer_key_inside_the_plugin(self):
        for path in PLUGIN.rglob("*"):
            if path.is_dir():
                self.assertNotIn(path.name, ANSWER_KEYS, path.relative_to(ROOT))

    def test_marketplace_points_at_the_plugin_folder(self):
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        sources = [entry["source"] for entry in market["plugins"]]
        self.assertEqual(sources, ["./plugin"])
        self.assertTrue((PLUGIN / ".claude-plugin" / "plugin.json").exists())

    def test_manifest_skills_path_resolves(self):
        manifest = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        skills = (PLUGIN / manifest["skills"]).resolve()
        self.assertTrue(skills.is_dir())
        self.assertTrue(any(skills.glob("*/SKILL.md")))


if __name__ == "__main__":
    unittest.main()
