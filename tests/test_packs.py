import importlib.util
import re
import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKS = sorted(p for p in (ROOT / "packs").iterdir() if p.is_dir())
spec = importlib.util.spec_from_file_location("route", ROOT / "plugin" / "skills" / "triage" / "scripts" / "route.py")
route = importlib.util.module_from_spec(spec)
spec.loader.exec_module(route)
RESERVED = {"R1", "R2", "R3", "R4", "R5", "R6", "S1", "S2"}
ROW_ID = re.compile(r"^### ([A-Z0-9]+-[A-Z0-9]+-[0-9]+)", re.M)


def load(path):
    with path.open("rb") as handle:
        return tomllib.load(handle)


class Packs(unittest.TestCase):
    def test_there_is_a_pack(self):
        self.assertTrue(PACKS)

    def test_authority(self):
        for pack in PACKS:
            with self.subTest(pack=pack.name):
                en = load(pack / "en" / "authority" / "authority.toml")
                zh = load(pack / "zh-TW" / "authority" / "authority.toml")
                self.assertEqual(en["status"], "unconfigured")
                self.assertEqual(en["thresholds"], zh["thresholds"])
                self.assertEqual([(r["decision_type"], len(r["deciders"])) for r in en["row"]], [(r["decision_type"], len(r["deciders"])) for r in zh["row"]])
                for row in en["row"]:
                    if len(row["deciders"]) > 1:
                        bands = en["thresholds"][row["side"]]["bands"]
                        self.assertEqual(len(bands), len(row["deciders"]) - 1, row["decision_type"])
                        self.assertTrue(all(b == 0 for b in bands), "ship thresholds as zeros")

    def test_reserved_and_escalation(self):
        base = set(load(ROOT / "packs" / "saas-tw" / "en" / "authority" / "escalation.toml")["triggers"])
        for pack in PACKS:
            with self.subTest(pack=pack.name):
                for language in ("en", "zh-TW"):
                    reserved = load(pack / language / "authority" / "reserved.toml")
                    items = {k for k, v in reserved.items() if isinstance(v, dict)}
                    self.assertLessEqual(items, RESERVED)
                    triggers = set(load(pack / language / "authority" / "escalation.toml")["triggers"])
                    self.assertLessEqual(base, triggers)
                    self.assertLessEqual(len(triggers - base), 3)

    def test_exposure_tiers_are_x(self):
        for pack in PACKS:
            for language in ("en", "zh-TW"):
                with self.subTest(pack=pack.name, language=language):
                    authority = load(pack / language / "authority" / "authority.toml")
                    for row in authority.get("risk_accept", []):
                        self.assertRegex(row["tier"], r"^X[0-3]$")

    def test_no_comments_in_toml(self):
        roots = [ROOT / "packs", ROOT / "plugin" / "skills" / "setup" / "assets" / "room", ROOT / "evals"]
        for root in roots:
            for path in root.rglob("*.toml"):
                with self.subTest(path=str(path.relative_to(ROOT))):
                    lines = path.read_text(encoding="utf-8").splitlines()
                    self.assertFalse([l for l in lines if l.lstrip().startswith("#")])

    def test_playbook_rows(self):
        for pack in PACKS:
            for path in (pack / "zh-TW" / "playbook").glob("*.md"):
                with self.subTest(pack=pack.name, file=path.name):
                    zh = path.read_text(encoding="utf-8")
                    en = (pack / "en" / "playbook" / path.name).read_text(encoding="utf-8")
                    self.assertEqual(ROW_ID.findall(zh), ROW_ID.findall(en))
                    for text in (zh, en):
                        self.assertNotRegex(text, r"(?m)^- (state|status): (proposed|observed|approved)")
                        self.assertNotRegex(text, r"state: (proposed|observed|approved) ·")

    def test_no_sign_off_fields(self):
        for pack in PACKS:
            for path in pack.rglob("*.md"):
                with self.subTest(file=str(path.relative_to(ROOT))):
                    head = path.read_text(encoding="utf-8").split("\n---", 1)[0]
                    self.assertNotIn("qualified_here", head)
                    self.assertNotIn("reviewed_by", head)

    def test_shipped_pack_routes_red(self):
        for pack in PACKS:
            for language in ("en", "zh-TW"):
                with self.subTest(pack=pack.name, language=language), tempfile.TemporaryDirectory() as tmp:
                    room = Path(tmp)
                    shutil.copytree(ROOT / "plugin" / "skills" / "setup" / "assets" / "room" / language, room, dirs_exist_ok=True)
                    shutil.copytree(pack / language, room, dirs_exist_ok=True)
                    first = load(room / "authority" / "authority.toml")["row"][0]["decision_type"]
                    result = route.route(route.load_room(room), {"decision_type": first, "value": 1})
                    self.assertEqual(result["colour"], "RED")
                    self.assertEqual(result["kind"], "not_set_up")


if __name__ == "__main__":
    unittest.main()
