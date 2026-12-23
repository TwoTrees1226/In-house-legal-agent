import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = ROOT / "core"
PLUGIN = ROOT / "plugin"
SKILLS = PLUGIN / "skills"
SHIPPED = ("LICENSE", "NOTICE.md")


def targets():
    return sorted(p / "_core" for p in SKILLS.iterdir() if (p / "SKILL.md").exists())


def check():
    problems = []
    sources = {p.name: p.read_bytes() for p in CORE.glob("*.md")}
    for target in targets():
        present = {p.name for p in target.glob("*.md")} if target.exists() else set()
        for name, data in sources.items():
            copy = target / name
            if not copy.exists():
                problems.append(f"{copy.relative_to(ROOT)}: missing; run scripts/sync_core.py")
            elif copy.read_bytes() != data:
                problems.append(f"{copy.relative_to(ROOT)}: differs from core/{name}; edit core/ and run scripts/sync_core.py")
        for extra in sorted(present - set(sources)):
            problems.append(f"{(target / extra).relative_to(ROOT)}: not in core/; delete it or add it to core/")
    for name in SHIPPED:
        copy = PLUGIN / name
        if not copy.exists():
            problems.append(f"{copy.relative_to(ROOT)}: missing; run scripts/sync_core.py")
        elif copy.read_bytes() != (ROOT / name).read_bytes():
            problems.append(f"{copy.relative_to(ROOT)}: differs from {name}; edit {name} and run scripts/sync_core.py")
    return problems


def sync():
    for target in targets():
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True)
        for source in CORE.glob("*.md"):
            shutil.copyfile(source, target / source.name)
    for name in SHIPPED:
        shutil.copyfile(ROOT / name, PLUGIN / name)


def main():
    parser = argparse.ArgumentParser(description="Copy core/ into every plugin/skills/*/_core/ and the licence files into plugin/, so the plugin works on its own.")
    parser.add_argument("--check", action="store_true", help="fail if any copy differs, change nothing")
    args = parser.parse_args()
    if args.check:
        problems = check()
        for line in problems:
            print(line)
        sys.exit(1 if problems else 0)
    sync()
    print(f"synced core/ into {len(targets())} skills")


if __name__ == "__main__":
    main()
