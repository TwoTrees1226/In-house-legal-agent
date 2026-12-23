import argparse
import csv
import json
import sys
import tomllib
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

BANDS = [("overdue", None, -1), ("act_now", 0, 13), ("this_month", 14, 44), ("horizon", 45, 89)]
DEFAULT_LEAD_DAYS = [14, 3, 0]


def parse_date(value):
    value = (value or "").strip()
    if not value or value.lower() == "unknown":
        return None
    return date.fromisoformat(value)


def action_date(row):
    due = parse_date(row.get("due_date")) or parse_date(row.get("end_date"))
    if due is None:
        return None, None
    notice = (row.get("notice_days") or "").strip()
    if notice.isdigit() and int(notice) > 0:
        return due - timedelta(days=int(notice)), due
    return due, due


def load_holidays(path):
    days = set()
    if path and Path(path).exists():
        with open(path, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                value = parse_date(row.get("date"))
                if value:
                    days.add(value)
    return days


def business_day_before(day, holidays):
    while day.weekday() >= 5 or day in holidays:
        day -= timedelta(days=1)
    return day


def upcoming(rows, today, days, holidays=None, owner=None):
    holidays = holidays or set()
    items = []
    for row in rows:
        if (row.get("status") or "").strip().lower() in {"done", "closed"}:
            continue
        if owner and (row.get("owner") or "").strip() != owner:
            continue
        act, due = action_date(row)
        if act is None:
            items.append({"id": row.get("id"), "obligation": row.get("obligation"), "act_by": None, "due": None, "owner": row.get("owner"), "contract_id": row.get("contract_id"), "note": "no date"})
            continue
        adjusted = business_day_before(act, holidays)
        if adjusted <= today + timedelta(days=days):
            item = {"id": row.get("id"), "obligation": row.get("obligation"), "act_by": adjusted.isoformat(), "due": due.isoformat(), "owner": row.get("owner"), "contract_id": row.get("contract_id"), "overdue": adjusted < today}
            if adjusted != act:
                item["act_by_unadjusted"] = act.isoformat()
            items.append(item)
    dated = sorted((i for i in items if i["act_by"]), key=lambda i: i["act_by"])
    return dated + [i for i in items if not i["act_by"]]


def escape(text):
    return (text or "").replace("\\", "\\\\").replace(";", r"\;").replace(",", r"\,").replace("\n", r"\n")


def band_of(item, today):
    if not item["act_by"]:
        return "no_date"
    gap = (date.fromisoformat(item["act_by"]) - today).days
    for name, low, high in BANDS:
        if (low is None and gap <= high) or (low is not None and low <= gap <= high):
            return name
    return "later"


def missing_holiday_years(items, holidays):
    years = {date.fromisoformat(i["act_by"]).year for i in items if i["act_by"] and not i.get("overdue")}
    known = {day.year for day in holidays}
    return sorted(years - known)


def upkeep(room, today, items, holidays):
    notes = []
    for year in missing_holiday_years(items, holidays):
        notes.append({"item": "holidays", "detail": f"obligations/holidays.csv has no {year} holidays; weekend shifts only"})
    review = parse_date(room.get("reminders", {}).get("review_authority_by"))
    if review and review <= today:
        notes.append({"item": "authority_review", "detail": f"authority files were due for review on {review.isoformat()}"})
    unknown = [i["id"] for i in items if not i["act_by"]]
    if unknown:
        notes.append({"item": "unknown_dates", "detail": f"{len(unknown)} register rows have no date"})
    return notes


def digest(items, today, notes):
    labels = {"overdue": "Overdue", "act_now": "Act now (0-13 days)", "this_month": "Decide this month (14-44 days)", "horizon": "On the horizon (45-89 days)", "later": "Later", "no_date": "No date in the register"}
    lines = [f"Obligations check, {today.isoformat()}", ""]
    grouped = {}
    for item in items:
        grouped.setdefault(band_of(item, today), []).append(item)
    if not items:
        lines.append("Nothing due in the window.")
    for name in ("overdue", "act_now", "this_month", "horizon", "later", "no_date"):
        if name not in grouped:
            continue
        lines.append(labels[name])
        for item in grouped[name]:
            when = item["act_by"] or "unknown"
            lines.append(f"- {item['obligation']} | act by {when} | owner {item['owner'] or 'unassigned'} | contract {item['contract_id']}")
        lines.append("")
    if notes:
        lines.append("Room upkeep")
        lines += [f"- {note['detail']}" for note in notes]
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def alarm_lines(item, lead_days):
    lines = []
    for lead in sorted(set(lead_days), reverse=True):
        trigger = "TRIGGER:PT9H" if lead == 0 else f"TRIGGER:-P{lead}D"
        lines += ["BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{escape(item['obligation'])}", trigger, "END:VALARM"]
    return lines


def to_ics(items, stamp, lead_days=None):
    lead_days = DEFAULT_LEAD_DAYS if lead_days is None else lead_days
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//legal-room//obligations//EN", "CALSCALE:GREGORIAN"]
    for item in items:
        if not item["act_by"]:
            continue
        day = date.fromisoformat(item["act_by"])
        lines += [
            "BEGIN:VEVENT",
            f"UID:legal-room-{escape(str(item['id']))}-{day:%Y%m%d}",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{day:%Y%m%d}",
            f"DTEND;VALUE=DATE:{day + timedelta(days=1):%Y%m%d}",
            f"SUMMARY:{escape(item['obligation'])}",
            f"DESCRIPTION:{escape('contract ' + str(item['contract_id']) + ', owner ' + str(item['owner']) + ', due ' + item['due'])}",
        ]
        lines += alarm_lines(item, lead_days)
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


def load_room(path):
    if not path:
        return {}
    file = Path(path) / "room.toml"
    if not file.exists():
        return {}
    with file.open("rb") as handle:
        return tomllib.load(handle)


def main(argv=None):
    parser = argparse.ArgumentParser(description="List obligations due, write a calendar file with reminders, or print a digest.")
    parser.add_argument("--room", help="room folder; reads room.toml [reminders] and obligations/")
    parser.add_argument("--register", help="register CSV; defaults to <room>/obligations/register.csv")
    parser.add_argument("--holidays", help="holiday CSV with a date column; defaults to <room>/obligations/holidays.csv")
    parser.add_argument("--days", type=int, default=90)
    parser.add_argument("--today")
    parser.add_argument("--owner", help="only rows for this owner")
    parser.add_argument("--lead-days", help="comma-separated reminder days before the act-by date, e.g. 14,3,0")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--digest", action="store_true")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    if not args.register and not args.room:
        parser.error("give --room or --register")
    room = load_room(args.room)
    register = args.register or str(Path(args.room) / "obligations" / "register.csv")
    holidays_path = args.holidays or (str(Path(args.room) / "obligations" / "holidays.csv") if args.room else None)
    if args.lead_days is not None:
        lead_days = [int(x) for x in args.lead_days.split(",") if x.strip()]
    else:
        lead_days = room.get("reminders", {}).get("lead_days", DEFAULT_LEAD_DAYS)
    today = date.fromisoformat(args.today) if args.today else date.today()
    holidays = load_holidays(holidays_path)
    with open(register, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    items = upcoming(rows, today, args.days, holidays, args.owner)
    if args.out:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        Path(args.out).write_text(to_ics(items, stamp, lead_days), encoding="utf-8")
    if args.digest:
        sys.stdout.write(digest(items, today, upkeep(room, today, items, holidays)))
    elif args.list or not args.out:
        json.dump(items, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
