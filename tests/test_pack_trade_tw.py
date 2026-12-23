import importlib.util
import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "packs" / "trade-tw"
spec = importlib.util.spec_from_file_location("route", ROOT / "plugin" / "skills" / "triage" / "scripts" / "route.py")
route = importlib.util.module_from_spec(spec)
spec.loader.exec_module(route)
LANGS = {"en": "Legal Point Person", "zh-TW": "法務窗口"}
BANDS = {
    "sell": "[2000000, 10000000]",
    "buy": "[1000000, 5000000]",
    "credit": "[500000, 3000000]",
    "claims": "[100000, 1000000]",
    "advice": "[50000]",
}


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

    def test_trade_defaults(self):
        triggers = load("zh-TW", "escalation.toml")["triggers"]
        self.assertFalse(triggers["foreign_governing_law"])
        self.assertTrue(triggers["foreign_court_exclusive"])
        self.assertTrue(triggers["sanctions_or_export_control_hit"])
        self.assertIn("S1", load("zh-TW", "reserved.toml"))
        self.assertIn("S2", load("zh-TW", "reserved.toml"))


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
            text = path.read_text(encoding="utf-8").replace('status = "unconfigured"', 'status = "configured"')
            for side, bands in BANDS.items():
                zeros = "[0]" if side == "advice" else "[0, 0]"
                text = text.replace(f"[thresholds.{side}]\nbands = {zeros}", f"[thresholds.{side}]\nbands = {bands}")
            path.write_text(text, encoding="utf-8")
        return route.load_room(room)

    def test_unconfigured_is_red(self):
        for language in LANGS:
            result = route.route(self.room(language, configured=False), {"decision_type": "sell.export.our_terms", "value": 100000})
            self.assertEqual(result["colour"], "RED", language)

    def test_template_positions_never_green(self):
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "sell.export.our_terms", "value": 100000, "material_dimensions": ["PAY"], "positions": {"PAY": "template"}})
            self.assertNotEqual(result["colour"], "GREEN", language)

    def test_own_terms_sale_bands(self):
        for language in LANGS:
            low = route.route(self.room(language), {"decision_type": "sell.export.our_terms", "value": 100000, "material_dimensions": ["PAY"], "positions": {"PAY": "approved"}})
            high = route.route(self.room(language), {"decision_type": "sell.export.our_terms", "value": 20000000, "material_dimensions": ["PAY"], "positions": {"PAY": "approved"}})
            self.assertEqual(low["colour"], "GREEN", language)
            self.assertNotEqual(low["deciders"], high["deciders"], language)

    def test_credit_has_its_own_bands(self):
        for language in LANGS:
            small = route.route(self.room(language), {"decision_type": "credit.open_account", "value": 100000, "material_dimensions": ["PAY"], "positions": {"PAY": "approved"}})
            large = route.route(self.room(language), {"decision_type": "credit.open_account", "value": 1000000, "material_dimensions": ["PAY"], "positions": {"PAY": "approved"}})
            self.assertNotEqual(small["deciders"], large["deciders"], language)

    def test_export_control_reserved_item_is_red(self):
        for language, legal in LANGS.items():
            result = route.route(self.room(language), {"decision_type": "sell.export.our_terms", "value": 100000, "reserved_triggers": ["S1"]})
            self.assertEqual(result["colour"], "RED", language)

    def test_sanctions_hit_goes_to_lawyer(self):
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "sell.export.our_terms", "value": 100000, "escalation_triggers": ["sanctions_or_export_control_hit"]})
            self.assertEqual(result["level"], "ask_a_lawyer", language)

    def test_foreign_law_alone_does_not_go_to_lawyer(self):
        for language in LANGS:
            result = route.route(self.room(language), {"decision_type": "sell.export.negotiated", "value": 100000, "escalation_triggers": ["foreign_governing_law"]})
            self.assertNotEqual(result.get("level"), "ask_a_lawyer", language)


if __name__ == "__main__":
    unittest.main()
