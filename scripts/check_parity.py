import csv
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PENDING = ROOT / "TRANSLATION_PENDING"
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
FIELD = re.compile(r"\{\{\s*([A-Za-z0-9_.]+)\s*\}\}")


def pending():
    if not PENDING.exists():
        return set()
    return {line.strip() for line in PENDING.read_text(encoding="utf-8").splitlines() if line.strip() and not line.startswith("#")}


def headings(text):
    in_code = False
    count = 0
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        elif not in_code and re.match(r"^#{1,6} ", line):
            count += 1
    return count


def toml_keys(data, prefix=""):
    keys = set()
    if isinstance(data, dict):
        for key, value in data.items():
            path = f"{prefix}.{key}" if prefix else key
            keys.add(path)
            keys |= toml_keys(value, path)
    elif isinstance(data, list):
        for index, item in enumerate(data):
            keys |= toml_keys(item, f"{prefix}[{index}]")
    return keys


def compare(left, right):
    issues = []
    suffix = left.suffix
    if suffix == ".md":
        a, b = left.read_text(encoding="utf-8"), right.read_text(encoding="utf-8")
        if headings(a) != headings(b):
            issues.append(f"heading count {headings(a)} vs {headings(b)}")
        fa, fb = set(FIELD.findall(a)), set(FIELD.findall(b))
        if fa != fb:
            issues.append(f"template fields differ: {sorted(fa ^ fb)}")
    elif suffix == ".toml":
        with left.open("rb") as ha, right.open("rb") as hb:
            ka, kb = toml_keys(tomllib.load(ha)), toml_keys(tomllib.load(hb))
        if ka != kb:
            issues.append(f"TOML keys differ: {sorted(ka ^ kb)}")
    elif suffix == ".csv":
        with left.open(encoding="utf-8") as ha, right.open(encoding="utf-8") as hb:
            if next(csv.reader(ha), []) != next(csv.reader(hb), []):
                issues.append("CSV headers differ")
    return issues


def tree_pairs():
    for en in sorted(ROOT.rglob("en")):
        if not en.is_dir() or SKIP_DIRS & set(en.parts):
            continue
        zh = en.parent / "zh-TW"
        if zh.is_dir():
            yield en, zh


def file_pairs():
    for zh in sorted(ROOT.rglob("*.zh-TW.md")):
        if SKIP_DIRS & set(zh.parts):
            continue
        yield zh.with_name(zh.name.replace(".zh-TW.md", ".md")), zh


def main():
    skip = pending()
    problems = []
    for en, zh in tree_pairs():
        en_files = {p.relative_to(en) for p in en.rglob("*") if p.is_file()}
        zh_files = {p.relative_to(zh) for p in zh.rglob("*") if p.is_file()}
        for missing in sorted(en_files ^ zh_files):
            side = "zh-TW" if missing in en_files else "en"
            rel = str((en.parent / side / missing).relative_to(ROOT))
            if rel not in skip:
                problems.append(f"{rel}: missing (exists in the other language)")
        for rel in sorted(en_files & zh_files):
            label = str((en.parent / "{en,zh-TW}" / rel).relative_to(ROOT))
            if str((en / rel).relative_to(ROOT)) in skip or str((zh / rel).relative_to(ROOT)) in skip:
                continue
            for issue in compare(en / rel, zh / rel):
                problems.append(f"{label}: {issue}")
    for en, zh in file_pairs():
        if str(zh.relative_to(ROOT)) in skip:
            continue
        if not en.exists():
            problems.append(f"{en.relative_to(ROOT)}: missing English counterpart of {zh.name}")
            continue
        for issue in compare(en, zh):
            problems.append(f"{en.relative_to(ROOT)} vs {zh.name}: {issue}")
    for line in problems:
        print(line)
    print(f"parity: {len(problems)} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
