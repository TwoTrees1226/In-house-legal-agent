import importlib.util
import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "packs" / "saas-tw"
spec = importlib.util.spec_from_file_location("route", ROOT / "plugin" / "skills" / "triage" / "scripts" / "route.py")
route = importlib.util.module_from_spec(spec)
spec.loader.exec_module(route)


def load(language, name):
    with (PACK / language / "authority" / name).open("rb") as handle:
        return tomllib.load(handle)


class PackRouting(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.room = Path(self.dir.name)
        shutil.copytree(ROOT / "plugin" / "skills" / "setup" / "assets" / "room" / "en", self.room, dirs_exist_ok=True)
        shutil.copytree(PACK / "en", self.room, dirs_exist_ok=True)

    def tearDown(self):
        self.dir.cleanup()

    def configure(self):
        path = self.room / "authority" / "authority.toml"
        text = path.read_text(encoding="utf-8")
        text = text.replace('status = "unconfigured"', 'status = "configured"')
        text = text.replace("[thresholds.sell]\nbands = [0, 0]", "[thresholds.sell]\nbands = [500000, 3000000]")
        text = text.replace("[thresholds.buy]\nbands = [0, 0]", "[thresholds.buy]\nbands = [200000, 1000000]")
        text = text.replace("[thresholds.advice]\nbands = [0]", "[thresholds.advice]\nbands = [50000]")
        path.write_text(text, encoding="utf-8")

    def run_route(self, findings):
        return route.route(route.load_room(self.room), findings)

    def test_template_positions_never_green(self):
        self.configure()
        result = self.run_route({"decision_type": "sell.subscription.standard", "value": 300000, "material_dimensions": ["LIA"], "positions": {"LIA": "template"}})
        self.assertEqual(result["colour"], "YELLOW")
        self.assertEqual(result["deciders"], ["Head of Sales"])

    def test_customer_paper_mid_band(self):
        self.configure()
        result = self.run_route({"decision_type": "sell.customer_paper", "value": 1200000, "material_dimensions": ["LIA"], "positions": {"LIA": "approved"}})
        self.assertEqual(result["colour"], "GREEN")
        self.assertEqual(result["deciders"], ["CEO + Legal Point Person"])

    def test_saas_specific_reserved_item(self):
        self.configure()
        result = self.run_route({"decision_type": "sell.subscription.negotiated", "value": 100000, "reserved_triggers": ["S1"]})
        self.assertEqual(result["colour"], "RED")
        self.assertEqual(result["set_by"], "T1")
        self.assertIn("CEO + Legal Point Person", result["deciders"])

    def test_pack_escalation_trigger(self):
        self.configure()
        result = self.run_route({"decision_type": "sell.customer_paper", "value": 100000, "escalation_triggers": ["foreign_governing_law"]})
        self.assertEqual(result["level"], "ask_a_lawyer")


if __name__ == "__main__":
    unittest.main()
