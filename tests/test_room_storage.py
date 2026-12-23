import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROOM = ROOT / "plugin" / "skills" / "setup" / "assets" / "room"


class RoomStorage(unittest.TestCase):
    def test_room_template_has_storage(self):
        for language in ("en", "zh-TW"):
            with self.subTest(language=language):
                data = tomllib.loads((ROOM / language / "room.toml").read_text(encoding="utf-8"))
                self.assertEqual(set(data["storage"]), {"kind", "path", "folder_id", "folder_url", "synced_by"})
                self.assertEqual(data["storage"]["kind"], "")

    def test_every_skill_reads_room_access(self):
        for skill in sorted((ROOT / "plugin" / "skills").iterdir()):
            if not (skill / "SKILL.md").exists():
                continue
            with self.subTest(skill=skill.name):
                self.assertTrue((skill / "_core" / "room-access.md").exists())
                self.assertIn("five files in `_core/`", (skill / "SKILL.md").read_text(encoding="utf-8"))

    def test_setup_points_to_storage_reference(self):
        text = (ROOT / "plugin" / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/storage.md", text)
        self.assertTrue((ROOT / "plugin" / "skills" / "setup" / "references" / "storage.md").exists())


if __name__ == "__main__":
    unittest.main()
