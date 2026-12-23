import importlib.util
import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "packs" / "ecommerce-tw"
spec = importlib.util.spec_from_file_location("route", ROOT / "plugin" / "skills" / "triage" / "scripts" / "route.py")
route = importlib.util.module_from_spec(spec)
spec.loader.exec_module(route)
LANGS = {"en": "Legal Point Person", "zh-TW": "法務窗口"}


def load(language, name):
    with (PACK / language / "authority" / name).open("rb") as handle:
        return tomllib.load(handle)


class Parity(unittest.TestCase):
    def test_rows_match(self):
        en, zh = load("en", "authority.toml"), load("zh-TW", "authority.toml")
        self.assertEqual([r["decision_type"] for r in en["row"]], [r["decision_type"] for r in zh["row"]])
        self.assertEqual([len(r["deciders"]) for r in en["row"]], [len(r["deciders"]) for r in zh["row"]])
        self.assertEqual([r["legal_role"] for r in en["row"]], [r["legal_role"] for r in zh["row"]])
        self.assertEqual(en["thresholds"], zh["thresholds"])

    def test_reserved_and_escalation_match(self):
        en, zh = load("en", "reserved.toml"), load("zh-TW", "reserved.toml")
        self.assertEqual(sorted(en), sorted(zh))
        for key, value in zh.items():
            if isinstance(value, dict):
                self.assertEqual({k: v for k, v in value.items() if k != "label"}, {k: v for k, v in en[key].items() if k != "label"})
        self.assertEqual(load("en", "escalation.toml"), load("zh-TW", "escalation.toml"))

    def test_no_approved_positions_shipped(self):
        for language in LANGS:
            for path in (PACK / language / "playbook").glob("*.md"):
                self.assertNotIn("state: approved", path.read_text(encoding="utf-8"), path)


class Routing(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.dir.cleanup()

    def room(self, language, configured=True):
        room = Path(self.dir.name) / language
        shutil.copytree(ROOT / "plugin" / "skills" / "setup" / "assets" / "room" / language, room, dirs_exist_ok=True)
        shutil.copytree(PACK / language, room, dirs_exist_ok=True)
        if configured:
            path = room / "authority" / "authority.toml"
            text = path.read_text(encoding="utf-8")
            text = text.replace('status = "unconfigured"', 'status = "configured"')
            text = text.replace("[thresholds.sell]\nbands = [0, 0]", "[thresholds.sell]\nbands = [300000, 1500000]")
            text = text.replace("[thresholds.buy]\nbands = [0, 0]", "[thresholds.buy]\nbands = [100000, 500000]")
            text = text.replace("[thresholds.advice]\nbands = [0]", "[thresholds.advice]\nbands = [30000]")
            path.write_text(text, encoding="utf-8")
        return route.load_room(room)

    def test_unconfigured_is_red(self):
        for language in LANGS:
            result = route.route(self.room(language, configured=False), {"decision_type": "buy.kol", "value": 50000})
            self.assertEqual(result["colour"], "RED", language)

    def test_template_positions_never_green(self):
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "buy.kol", "value": 50000, "material_dimensions": ["PUB"], "positions": {"PUB": "template"}})
            self.assertEqual(result["colour"], "YELLOW", language)

    def test_kol_bands(self):
        expected = {"en": "Head of Marketing + Head of Finance", "zh-TW": "行銷負責人 + 財務負責人"}
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "buy.kol", "value": 200000, "material_dimensions": ["PUB"], "positions": {"PUB": "approved"}})
            self.assertEqual(result["colour"], "GREEN", language)
            self.assertEqual(result["deciders"], [expected[language]])

    def test_event_row_ignores_amount(self):
        for language, legal in LANGS.items():
            result = route.route(self.room(language), {"decision_type": "consumer.terms_change", "value": 0, "material_dimensions": ["CHG"], "positions": {"CHG": "approved"}})
            self.assertIn(legal, result["deciders"][0], language)

    def test_consumer_scale_reserved_item(self):
        for language, legal in LANGS.items():
            result = route.route(self.room(language), {"decision_type": "consumer.order_cancel", "value": 0, "reserved_triggers": ["S1"]})
            self.assertEqual(result["colour"], "RED", language)
            self.assertTrue(any(legal in d for d in result["deciders"]), language)

    def test_product_safety_goes_to_lawyer(self):
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "buy.supplier", "value": 50000, "escalation_triggers": ["product_safety_or_recall"]})
            self.assertEqual(result["level"], "ask_a_lawyer", language)


if __name__ == "__main__":
    unittest.main()
