import importlib.util
import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "packs" / "manufacturing-tw"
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

    def test_industry_items(self):
        reserved = load("zh-TW", "reserved.toml")
        self.assertIn("S1", reserved)
        self.assertIn("S2", reserved)
        triggers = load("zh-TW", "escalation.toml")["triggers"]
        for key in ("product_injury_or_recall", "workplace_or_environmental_incident", "export_control_hit"):
            self.assertIs(triggers[key], True)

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
            text = text.replace("[thresholds.sell]\nbands = [0, 0]", "[thresholds.sell]\nbands = [1000000, 10000000]")
            text = text.replace("[thresholds.buy]\nbands = [0, 0]", "[thresholds.buy]\nbands = [300000, 3000000]")
            text = text.replace("[thresholds.advice]\nbands = [0]", "[thresholds.advice]\nbands = [50000]")
            path.write_text(text, encoding="utf-8")
        return route.load_room(room)

    def test_unconfigured_is_red(self):
        for language in LANGS:
            result = route.route(self.room(language, configured=False), {"decision_type": "buy.outsourced_processing", "value": 100000})
            self.assertEqual(result["colour"], "RED", language)

    def test_template_positions_never_green(self):
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "sell.customer_terms", "value": 500000, "material_dimensions": ["REF"], "positions": {"REF": "template"}})
            self.assertNotEqual(result["colour"], "GREEN", language)

    def test_equipment_bands(self):
        expected = {"en": "Plant Manager + Finance", "zh-TW": "廠長 + 財務"}
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "buy.equipment", "value": 1000000, "material_dimensions": ["SLA"], "positions": {"SLA": "approved"}})
            self.assertEqual(result["colour"], "GREEN", language)
            self.assertEqual(result["deciders"], [expected[language]])

    def test_delay_cascade_reserved_item(self):
        for language, legal in LANGS.items():
            result = route.route(self.room(language), {"decision_type": "sell.customer_terms", "value": 500000, "reserved_triggers": ["S1"]})
            self.assertEqual(result["colour"], "RED", language)
            self.assertTrue(any(legal in d for d in result["deciders"]), language)

    def test_plant_liability_reserved_item(self):
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "buy.onsite_work", "value": 100000, "reserved_triggers": ["S2"]})
            self.assertEqual(result["colour"], "RED", language)

    def test_recall_goes_to_lawyer(self):
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "sell.quality_agreement", "value": 100000, "escalation_triggers": ["product_injury_or_recall"]})
            self.assertEqual(result["level"], "ask_a_lawyer", language)


if __name__ == "__main__":
    unittest.main()
