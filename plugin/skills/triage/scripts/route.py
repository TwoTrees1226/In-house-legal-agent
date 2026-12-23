import argparse
import json
import sys
import tomllib
from pathlib import Path

RANK = {"GREEN": 0, "YELLOW": 1, "RED": 2}
LEVELS = {1: "decide_yourself", 2: "decide_with_facts", 3: "check_with_legal", 4: "ask_a_lawyer"}
ROUTES = ("advise", "legal", "lawyer")


def load_toml(path):
    if not path.exists():
        return None
    with path.open("rb") as handle:
        return tomllib.load(handle)


def load_room(room_dir):
    room_dir = Path(room_dir)
    return {
        "room": load_toml(room_dir / "room.toml") or {},
        "authority": load_toml(room_dir / "authority" / "authority.toml"),
        "reserved": load_toml(room_dir / "authority" / "reserved.toml"),
        "escalation": load_toml(room_dir / "authority" / "escalation.toml"),
    }


def decider_name(room):
    name = room.get("decider", {}).get("name", "")
    return name or "decider"


def legal_contact(room):
    contact = room.get("legal_contact", {})
    return contact.get("name") or contact.get("role") or ""


def lawyer_name(room):
    return room.get("outside_counsel", {}).get("name") or ""


def escalation_routes(room, escalation, findings, value):
    triggers = escalation.get("triggers", {})
    routes = escalation.get("routes", {})
    default = routes.get("default", "lawyer")
    fallback = routes.get("fallback", "lawyer")
    fired = [t for t in findings.get("escalation_triggers", []) if triggers.get(t) is True]
    for key in ("amount_above", "check_with_legal_above"):
        limit = triggers.get(key, 0)
        if isinstance(limit, (int, float)) and not isinstance(limit, bool) and limit > 0 and value is not None and value > limit:
            fired.append(key)
    if findings.get("unevaluated") and triggers.get("could_not_evaluate") is True:
        fired.append("could_not_evaluate")
    grouped = {name: [] for name in ROUTES}
    for trigger in dict.fromkeys(fired):
        target = routes.get(trigger, default)
        grouped[target if target in grouped else "lawyer"].append(trigger)
    note = None
    if not legal_contact(room) and grouped["legal"]:
        moved = grouped["legal"]
        grouped["legal"] = []
        grouped[fallback if fallback in grouped else "lawyer"].extend(moved)
        note = "no legal contact on file"
    return grouped, note


def bands_ready(authority):
    bands = authority.get("band", [])
    return bool(bands) and all(band.get("decider") for band in bands)


def is_configured(authority):
    if not authority or authority.get("status") == "unconfigured":
        return False
    return bands_ready(authority) or bool(authority.get("row"))


def find_row(authority, decision_type):
    if not decision_type:
        return None
    for row in authority.get("row", []):
        if row.get("decision_type") == decision_type:
            return row
    return None


def row_decider(authority, row, value):
    deciders = row.get("deciders", [])
    if len(deciders) == 1:
        return deciders[0], None
    limits = authority.get("thresholds", {}).get(row.get("side", ""), {}).get("bands", [])
    if value is None:
        return None, "value unknown"
    if len(limits) != len(deciders) - 1 or not all(limit > 0 for limit in limits):
        return None, f"thresholds for {row.get('side')} not set"
    for index, limit in enumerate(limits):
        if value <= limit:
            return deciders[index], None
    return deciders[-1], None


def pick_band(bands, value):
    ordered = sorted(bands, key=lambda band: float("inf") if band.get("max_value", -1) < 0 else band["max_value"])
    for band in ordered:
        limit = band.get("max_value", -1)
        if limit < 0 or value <= limit:
            return band
    return ordered[-1]


def route(room_data, findings):
    room = room_data["room"]
    authority = room_data["authority"]
    reserved = room_data["reserved"] or {}
    mode = room.get("mode", "light")
    value = findings.get("value")
    hits = []
    deciders = []

    grouped, note = escalation_routes(room, room_data["escalation"] or {}, findings, value)
    if grouped["lawyer"]:
        hits.append({"colour": "RED", "test": "E", "detail": grouped["lawyer"], "level": 4})
        deciders.append(decider_name(room))
    if grouped["legal"]:
        hits.append({"colour": "RED", "test": "E", "detail": grouped["legal"], "level": 3})
        deciders.append(decider_name(room))

    if not is_configured(authority):
        hits.append({"colour": "RED", "test": "T0", "detail": "authority not set up", "level": 2, "kind": "not_set_up"})
        deciders.append(decider_name(room))
    else:
        reserved_hits = [r for r in findings.get("reserved_triggers", []) if r != "R6" and reserved.get(r, {}).get("enabled", True)]
        if reserved_hits:
            hits.append({"colour": "RED", "test": "T1", "detail": reserved_hits, "level": 2})
            deciders.append(reserved.get("decider") or decider_name(room))
        row = find_row(authority, findings.get("decision_type"))
        if row is not None:
            decider, problem = row_decider(authority, row, value)
            if problem:
                hits.append({"colour": "RED", "test": "T2", "detail": problem, "level": 2})
            else:
                deciders.append(decider)
        elif not bands_ready(authority):
            hits.append({"colour": "RED", "test": "T2", "detail": f"no authority row for {findings.get('decision_type')}", "level": 2})
        elif value is None:
            hits.append({"colour": "RED", "test": "T2", "detail": "value unknown", "level": 2})
        else:
            band = pick_band(authority["band"], value)
            deciders.append(band["decider"] if not band.get("with") else f"{band['decider']} + {band['with']}")

    positions = findings.get("positions", {})
    uncovered = [d for d in findings.get("material_dimensions", []) if positions.get(d) != "approved"]
    if uncovered:
        strict = mode == "full" and reserved.get("R6", {}).get("enabled", True)
        hits.append({"colour": "RED" if strict else "YELLOW", "test": "T4", "detail": uncovered, "level": 2})

    for test in findings.get("unevaluated", []):
        hits.append({"colour": "RED", "test": test, "detail": "could not be evaluated", "level": 2})

    escalation = escalation_summary(room, grouped, note)

    if not hits:
        return {"colour": "GREEN", "kind": "ok", "set_by": None, "level": LEVELS[1], "deciders": deciders, "hits": [], "escalation": escalation}

    worst = max(hits, key=lambda hit: (hit["level"] if hit["level"] >= 3 else 0, RANK[hit["colour"]]))
    colour = max((hit["colour"] for hit in hits), key=RANK.get)
    level = max(hit["level"] for hit in hits)
    kind = "not_set_up" if all(hit.get("kind") == "not_set_up" for hit in hits if hit["colour"] == "RED") and colour == "RED" else "substantive"
    unique = list(dict.fromkeys(deciders))
    return {"colour": colour, "kind": kind, "set_by": worst["test"], "level": LEVELS[level], "deciders": unique, "hits": hits, "escalation": escalation}


def escalation_summary(room, grouped, note):
    if grouped["lawyer"]:
        route_to, who = "lawyer", lawyer_name(room) or "no lawyer on file"
    elif grouped["legal"]:
        route_to, who = "legal", legal_contact(room)
    elif grouped["advise"]:
        route_to, who = "advise", legal_contact(room) or lawyer_name(room) or "no legal contact or lawyer on file"
    else:
        return None
    summary = {"route": route_to, "to": who, "triggers": {name: items for name, items in grouped.items() if items}}
    if note:
        summary["note"] = note
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description="Compute the colour and who may decide, from structured findings and the room's authority files.")
    parser.add_argument("--room", required=True, help="path to the room folder")
    parser.add_argument("--findings", required=True, help="path to a findings JSON file, or - for stdin")
    args = parser.parse_args(argv)
    raw = sys.stdin.read() if args.findings == "-" else Path(args.findings).read_text(encoding="utf-8")
    result = route(load_room(args.room), json.loads(raw))
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
