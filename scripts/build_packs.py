import argparse
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKS = ROOT / "packs"
TARGET = ROOT / "plugin" / "skills" / "setup" / "assets" / "packs"


def differences(left, right):
    if not right.exists():
        return [f"{right.relative_to(ROOT)}: missing"]
    found = []
    stack = [filecmp.dircmp(left, right)]
    while stack:
        cmp = stack.pop()
        for name in cmp.left_only + cmp.right_only + cmp.diff_files:
            found.append(f"{Path(cmp.right, name).relative_to(ROOT)}: differs from packs/")
        stack.extend(cmp.subdirs.values())
    return found


def main():
    parser = argparse.ArgumentParser(description="Copy packs/ into the setup skill so it can install a pack on its own.")
    parser.add_argument("--check", action="store_true", help="fail if the setup skill's copy differs, change nothing")
    args = parser.parse_args()
    if args.check:
        problems = differences(PACKS, TARGET)
        for line in problems:
            print(line)
        sys.exit(1 if problems else 0)
    if TARGET.exists():
        shutil.rmtree(TARGET)
    shutil.copytree(PACKS, TARGET)
    print(f"copied packs/ into {TARGET.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
