import importlib.util
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("redline_check", ROOT / "plugin" / "skills" / "review" / "scripts" / "redline_check.py")
redline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(redline)

NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


def docx(path, paragraphs):
    xml = f'<w:document {NS}><w:body>' + "".join(f"<w:p>{p}</w:p>" for p in paragraphs) + "</w:body></w:document>"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", xml)


def run(text):
    return f"<w:r><w:t xml:space=\"preserve\">{text}</w:t></w:r>"


INS = '<w:ins w:id="1" w:author="Legal" w:date="2026-12-11T00:00:00Z"><w:r><w:t xml:space="preserve">{}</w:t></w:r></w:ins>'
DEL = '<w:del w:id="2" w:author="Legal" w:date="2026-12-11T00:00:00Z"><w:r><w:delText xml:space="preserve">{}</w:delText></w:r></w:del>'


class RedlineCheck(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.base = Path(self.dir.name)
        docx(self.base / "original.docx", [run("Liability is unlimited."), run("Term is five years.")])

    def tearDown(self):
        self.dir.cleanup()

    def test_clean_redline_passes(self):
        docx(self.base / "red.docx", [run("Liability is ") + DEL.format("unlimited") + INS.format("capped at 12 months' fees") + run("."), run("Term is five years.")])
        result = redline.check(self.base / "original.docx", self.base / "red.docx")
        self.assertTrue(all(item["pass"] for item in result.values()))

    def test_untracked_edit_is_caught(self):
        docx(self.base / "red.docx", [run("Liability is ") + DEL.format("unlimited") + INS.format("capped") + run("."), run("Term is three years.")])
        result = redline.check(self.base / "original.docx", self.base / "red.docx")
        self.assertFalse(result["all_rejected_equals_original"]["pass"])

    def test_no_revisions_fails(self):
        docx(self.base / "red.docx", [run("Liability is capped."), run("Term is five years.")])
        result = redline.check(self.base / "original.docx", self.base / "red.docx")
        self.assertFalse(result["revisions"]["pass"])


if __name__ == "__main__":
    unittest.main()
