import csv
import importlib.util
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("ics", ROOT / "plugin" / "skills" / "obligations" / "scripts" / "ics.py")
ics = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ics)

HEADER = (ROOT / "plugin" / "skills" / "setup" / "assets" / "room" / "en" / "obligations" / "register.csv").read_text(encoding="utf-8").strip().split(",")


def row(**values):
    base = {key: "" for key in HEADER}
    base.update(values)
    return base


class Obligations(unittest.TestCase):
    def test_notice_moves_action_date(self):
        act, due = ics.action_date(row(end_date="2027-03-31", notice_days="30"))
        self.assertEqual(act, date(2027, 3, 1))
        self.assertEqual(due, date(2027, 3, 31))

    def test_window_order_and_done(self):
        rows = [
            row(id="1", obligation="late", due_date="2027-02-01"),
            row(id="2", obligation="soon", due_date="2027-01-10"),
            row(id="3", obligation="far", due_date="2028-01-01"),
            row(id="4", obligation="closed", due_date="2027-01-05", status="done"),
            row(id="5", obligation="no date"),
        ]
        items = ics.upcoming(rows, date(2027, 1, 1), 60)
        self.assertEqual([i["id"] for i in items], ["2", "1", "5"])

    def test_escape(self):
        self.assertEqual(ics.escape("a;b,c\\d\ne"), r"a\;b\,c\\d\ne")

    def test_ics_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "register.csv"
            with path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=HEADER)
                writer.writeheader()
                writer.writerow(row(id="1", contract_id="C1", obligation="通知不續約, vendor", owner="CFO", end_date="2027-03-31", notice_days="30"))
            out = Path(tmp) / "due.ics"
            ics.main(["--register", str(path), "--today", "2027-01-01", "--out", str(out)])
            text = out.read_bytes().decode("utf-8")
            self.assertIn("DTSTART;VALUE=DATE:20270301", text)
            self.assertIn("SUMMARY:通知不續約\\, vendor", text)
            self.assertTrue(text.startswith("BEGIN:VCALENDAR\r\n"))

    def test_weekend_and_holiday_move_back(self):
        rows = [row(id="1", obligation="notice", end_date="2027-03-31", notice_days="27")]
        items = ics.upcoming(rows, date(2027, 1, 1), 120, {date(2027, 3, 4)})
        self.assertEqual(items[0]["act_by"], "2027-03-03")
        self.assertEqual(items[0]["act_by_unadjusted"], "2027-03-04")
        weekend = ics.upcoming([row(id="2", obligation="pay", due_date="2027-03-06")], date(2027, 1, 1), 120)
        self.assertEqual(weekend[0]["act_by"], "2027-03-05")

    def test_owner_filter(self):
        rows = [row(id="1", obligation="a", owner="CFO", due_date="2027-01-10"), row(id="2", obligation="b", owner="COO", due_date="2027-01-11")]
        self.assertEqual([i["id"] for i in ics.upcoming(rows, date(2027, 1, 1), 30, owner="COO")], ["2"])

    def test_alarms_follow_lead_days(self):
        items = [{"id": "1", "obligation": "x", "act_by": "2027-03-01", "due": "2027-03-31", "owner": "CFO", "contract_id": "C1"}]
        text = ics.to_ics(items, "20270101T000000Z", [30, 7, 0])
        self.assertEqual(text.count("BEGIN:VALARM"), 3)
        self.assertIn("TRIGGER:-P30D", text)
        self.assertIn("TRIGGER:PT9H", text)

    def test_digest_bands_and_upkeep(self):
        today = date(2027, 1, 1)
        rows = [
            row(id="1", obligation="late fee", owner="CFO", due_date="2026-12-30"),
            row(id="2", obligation="renewal notice", owner="CFO", end_date="2027-02-10", notice_days="30"),
            row(id="3", obligation="audit report", owner="COO", due_date="2027-03-01"),
            row(id="4", obligation="unknown term"),
        ]
        items = ics.upcoming(rows, today, 90)
        notes = ics.upkeep({"reminders": {"review_authority_by": "2026-12-01"}}, today, items, set())
        text = ics.digest(items, today, notes)
        for label in ("Overdue", "Act now", "On the horizon", "No date in the register", "Room upkeep", "authority files were due"):
            self.assertIn(label, text)
        self.assertLess(text.index("late fee"), text.index("renewal notice"))

    def test_room_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            room = Path(tmp)
            (room / "obligations").mkdir()
            (room / "room.toml").write_text("[reminders]\nlead_days = [5]\n", encoding="utf-8")
            with (room / "obligations" / "register.csv").open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=HEADER)
                writer.writeheader()
                writer.writerow(row(id="1", contract_id="C1", obligation="notice", owner="CFO", end_date="2027-03-31", notice_days="30"))
            (room / "obligations" / "holidays.csv").write_text("date,name\n2027-03-01,holiday\n", encoding="utf-8")
            out = room / "r.ics"
            ics.main(["--room", str(room), "--today", "2027-01-01", "--out", str(out)])
            text = out.read_text(encoding="utf-8")
            self.assertIn("DTSTART;VALUE=DATE:20270226", text)
            self.assertIn("TRIGGER:-P5D", text)


if __name__ == "__main__":
    unittest.main()
