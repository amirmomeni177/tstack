import importlib.util
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build", ROOT / "account-skills" / "build.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class AccountSkillBuild(unittest.TestCase):
    def test_zip_has_skill_folder_at_root_with_shared_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = build.build(Path(tmp))
            names = set(zipfile.ZipFile(archive).namelist())
        for expected in (
            "tstack-journal/SKILL.md",
            "tstack-journal/references/journal-schema.md",
            "tstack-journal/playbooks/ict-models-b-a-v1.md",
            "tstack-journal/scripts/whatif.py",
        ):
            self.assertIn(expected, names)
        self.assertTrue(all(n.startswith("tstack-journal/") for n in names))


if __name__ == "__main__":
    unittest.main()
