import argparse
import json
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def body(path):
    with zipfile.ZipFile(path) as archive:
        return ET.fromstring(archive.read("word/document.xml"))


def text(root, mode):
    parts = []
    for paragraph in root.iter(f"{W}p"):
        inserted = {node for ins in paragraph.iter(f"{W}ins") for node in ins.iter(f"{W}t")}
        chunks = []
        for node in paragraph.iter():
            if node.tag == f"{W}t" and not (mode == "rejected" and node in inserted):
                chunks.append(node.text or "")
            elif node.tag == f"{W}delText" and mode == "rejected":
                chunks.append(node.text or "")
        parts.append("".join(chunks))
    return "\n".join(p for p in parts if p.strip())


def check(original, redline):
    orig = body(original)
    red = body(redline)
    insertions = len(list(red.iter(f"{W}ins")))
    deletions = len(list(red.iter(f"{W}del")))
    original_text = text(orig, "accepted")
    rejected = text(red, "rejected")
    accepted = text(red, "accepted")
    return {
        "revisions": {"insertions": insertions, "deletions": deletions, "pass": insertions + deletions > 0},
        "all_accepted": {"text": accepted, "pass": accepted != original_text},
        "all_rejected_equals_original": {"pass": rejected == original_text},
    }


def main():
    parser = argparse.ArgumentParser(description="Three mechanical checks on a tracked-changes redline before it is sent.")
    parser.add_argument("--original", required=True)
    parser.add_argument("--redline", required=True)
    parser.add_argument("--show-accepted", action="store_true", help="print the all-accepted text")
    args = parser.parse_args()
    result = check(args.original, args.redline)
    if not args.show_accepted:
        result["all_accepted"].pop("text")
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    ok = all(item["pass"] for item in result.values())
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
