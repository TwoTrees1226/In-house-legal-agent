import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = ROOT / "scripts" / "budget.toml"


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip('"')
    return fields


def main():
    with LIMITS.open("rb") as handle:
        limits = tomllib.load(handle)
    problems = []
    catalog = 0
    for skill in sorted((ROOT / "plugin" / "skills").glob("*/SKILL.md")):
        text = skill.read_text(encoding="utf-8")
        fields = frontmatter(text)
        name = skill.parent.name
        description = fields.get("description", "")
        size = len(description.encode("utf-8"))
        catalog += size + len(name.encode("utf-8"))
        body = len(text.encode("utf-8"))
        if not description:
            problems.append(f"{name}: no description in frontmatter")
        if size > limits["description_bytes"]:
            problems.append(f"{name}: description is {size} bytes, limit {limits['description_bytes']}; move detail into SKILL.md")
        if body > limits["skill_md_bytes"]:
            problems.append(f"{name}: SKILL.md is {body} bytes, limit {limits['skill_md_bytes']}; move a case-specific part into references/")
        print(f"{name:12} description {size:4} B   SKILL.md {body:6} B")
    print(f"catalog total {catalog} B, limit {limits['catalog_bytes']}")
    if catalog > limits["catalog_bytes"]:
        problems.append(f"catalog is {catalog} bytes, limit {limits['catalog_bytes']}")
    for line in problems:
        print(line)
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
