import argparse
import csv
import json
import re
import sys
import tomllib
import zipfile
from pathlib import Path
from xml.etree import ElementTree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
MARKERS = [
    "fallback", "walk away", "walk-away", "walkaway", "bottom line", "our limit", "internal only", "do not share",
    "privileged", "legal advice", "our lawyer", "counsel advised", "approved position", "decided_by",
    "底線", "退讓", "讓步空間", "內部", "僅供內部", "勿外流", "不要讓對方", "律師意見", "律師建議", "法律意見", "機密",
]
LABELS = re.compile(r"\b(Colour:|Coverage:|Decided by:|GREEN|YELLOW|RED|R[1-6]|T[0-4]|X[0-3])\b")
TW_ID = re.compile(r"\b[A-Z][12]\d{8}\b")
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
MOBILE = re.compile(r"\b09\d{2}-?\d{3}-?\d{3}\b")


def read_text(path):
    path = Path(path)
    if path.suffix.lower() == ".docx":
        with zipfile.ZipFile(path) as archive:
            root = ElementTree.fromstring(archive.read("word/document.xml"))
        lines = []
        for para in root.iter(W + "p"):
            lines.append("".join(node.text or "" for node in para.iter() if node.tag in (W + "t", W + "delText")))
        return "\n".join(lines)
    return path.read_text(encoding="utf-8")


def load_toml(path):
    if not path.exists():
        return {}
    with path.open("rb") as handle:
        return tomllib.load(handle)


def csv_column(path, column):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return [row.get(column, "").strip() for row in csv.DictReader(handle)]


def numbers(data):
    found = set()
    if isinstance(data, dict):
        for value in data.values():
            found |= numbers(value)
    elif isinstance(data, list):
        for value in data:
            found |= numbers(value)
    elif isinstance(data, (int, float)) and not isinstance(data, bool) and data >= 1000:
        found.add(int(data))
    return found


def internal_limits(room_dir):
    limits = set()
    for name in ("authority.toml", "reserved.toml", "escalation.toml"):
        limits |= numbers(load_toml(room_dir / "authority" / name))
    room = load_toml(room_dir / "room.toml")
    limits |= numbers(room.get("outside_counsel", {}))
    return limits


def internal_people(room_dir):
    room = load_toml(room_dir / "room.toml")
    people = {room.get(section, {}).get("name", "") for section in ("decider", "outside_counsel", "legal_contact")}
    authority = load_toml(room_dir / "authority" / "authority.toml")
    for band in authority.get("band", []):
        people |= {band.get("decider", ""), band.get("with", "")}
    return {p for p in people if len(p) >= 2}


def counterparties(room_dir):
    names = csv_column(room_dir / "counterparties.csv", "legal_name") + csv_column(room_dir / "contracts" / "index.csv", "counterparty")
    return {n for n in names if len(n) >= 2}


def mask(value):
    return value[:2] + "*" * max(len(value) - 4, 1) + value[-2:]


def check(text, room_dir, recipient):
    room_dir = Path(room_dir)
    findings = []
    lowered = text.lower()
    recipient = (recipient or "").lower()
    lines = text.splitlines()

    def line_of(index):
        return text.count("\n", 0, index) + 1

    for name in sorted(counterparties(room_dir)):
        if recipient and (name.lower() in recipient or recipient in name.lower()):
            continue
        at = lowered.find(name.lower())
        if at >= 0:
            findings.append({"kind": "other_counterparty", "match": name, "line": line_of(at)})
    for person in sorted(internal_people(room_dir)):
        at = lowered.find(person.lower())
        if at >= 0:
            findings.append({"kind": "internal_person", "match": person, "line": line_of(at)})
    for limit in sorted(internal_limits(room_dir)):
        for form in {str(limit), f"{limit:,}"}:
            match = re.search(rf"(?<![\d,]){re.escape(form)}(?![\d,])", text)
            if match:
                findings.append({"kind": "internal_limit", "match": form, "line": line_of(match.start())})
                break
    for marker in MARKERS:
        at = lowered.find(marker.lower())
        if at >= 0:
            findings.append({"kind": "internal_marker", "match": marker, "line": line_of(at)})
    for match in LABELS.finditer(text):
        findings.append({"kind": "room_label", "match": match.group(0), "line": line_of(match.start())})
    for kind, pattern in (("national_id", TW_ID), ("mobile_number", MOBILE), ("email", EMAIL)):
        for match in pattern.finditer(text):
            if kind == "email" and recipient and recipient.split("@")[-1] in match.group(0).lower():
                continue
            findings.append({"kind": kind, "match": mask(match.group(0)), "line": line_of(match.start())})
    return {"clean": not findings, "lines": len(lines), "findings": findings}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Before text leaves the company, list what in it may be internal: other counterparties, internal names and limits, internal notes, room labels, personal data.")
    parser.add_argument("--room", required=True)
    parser.add_argument("--to", default="", help="the recipient's legal name or email domain")
    parser.add_argument("draft", help="a .txt, .md or .docx file")
    args = parser.parse_args(argv)
    json.dump(check(read_text(args.draft), args.room, args.to), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
