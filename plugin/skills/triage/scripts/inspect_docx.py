import argparse
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PARTS = re.compile(r"^word/(document|header\d*|footer\d*|footnotes|endnotes)\.xml$")
CORE = {"creator": "{http://purl.org/dc/elements/1.1/}creator", "last_modified_by": "{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}lastModifiedBy"}
WHITE = {"FFFFFF", "FFFFFE", "FEFEFE"}


def run_text(run):
    return "".join(node.text or "" for node in run.iter() if node.tag in (W + "t", W + "delText"))


def snippet(text, limit=80):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def inspect_part(name, root):
    found = []
    for tag, kind in ((W + "ins", "tracked_insertion"), (W + "del", "tracked_deletion")):
        for node in root.iter(tag):
            text = "".join(run_text(run) for run in node.iter(W + "r"))
            found.append({"kind": kind, "part": name, "author": node.get(W + "author", ""), "text": snippet(text)})
    for run in root.iter(W + "r"):
        props = run.find(W + "rPr")
        if props is None:
            continue
        text = run_text(run)
        if not text.strip():
            continue
        if props.find(W + "vanish") is not None or props.find(W + "specVanish") is not None:
            found.append({"kind": "hidden_text", "part": name, "text": snippet(text)})
        colour = props.find(W + "color")
        if colour is not None and (colour.get(W + "val") or "").upper() in WHITE:
            found.append({"kind": "white_text", "part": name, "text": snippet(text)})
        size = props.find(W + "sz")
        if size is not None and (size.get(W + "val") or "").isdigit() and int(size.get(W + "val")) <= 4:
            found.append({"kind": "tiny_text", "part": name, "text": snippet(text)})
    for node in root.iter(W + "instrText"):
        if re.search(r"\b(INCLUDETEXT|INCLUDEPICTURE|LINK)\b", node.text or ""):
            found.append({"kind": "linked_content", "part": name, "text": snippet(node.text or "")})
    return found


def inspect(path):
    findings = []
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        for name in names:
            if PARTS.match(name):
                findings += inspect_part(name, ElementTree.fromstring(archive.read(name)))
        if "word/comments.xml" in names:
            root = ElementTree.fromstring(archive.read("word/comments.xml"))
            for node in root.iter(W + "comment"):
                text = "".join(t.text or "" for t in node.iter(W + "t"))
                findings.append({"kind": "comment", "part": "word/comments.xml", "author": node.get(W + "author", ""), "text": snippet(text)})
        for name in names:
            if name.startswith("word/_rels/") and name.endswith(".rels"):
                for rel in ElementTree.fromstring(archive.read(name)):
                    if rel.get("TargetMode") == "External" and not rel.get("Type", "").endswith("/hyperlink"):
                        findings.append({"kind": "external_reference", "part": name, "text": snippet(rel.get("Target", ""))})
        embedded = [n for n in names if n.startswith("word/embeddings/")]
        if embedded:
            findings.append({"kind": "embedded_object", "part": "word/embeddings", "text": f"{len(embedded)} file(s)"})
        metadata = {}
        if "docProps/core.xml" in names:
            root = ElementTree.fromstring(archive.read("docProps/core.xml"))
            for key, tag in CORE.items():
                node = root.find(tag)
                if node is not None and node.text:
                    metadata[key] = node.text
    counts = {}
    for item in findings:
        counts[item["kind"]] = counts.get(item["kind"], 0) + 1
    return {"file": Path(path).name, "clean": not findings, "counts": counts, "findings": findings, "metadata": metadata}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Report what a .docx holds that a reader may not see: tracked changes, comments, hidden, white or tiny text, linked or embedded content.")
    parser.add_argument("docx")
    args = parser.parse_args(argv)
    json.dump(inspect(args.docx), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
