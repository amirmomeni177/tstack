import importlib.util
import re
import tempfile
import unittest
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_skills", ROOT / "scripts" / "build_skills.py")
build_skills = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_skills)
LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")


class AccountSkillZips(unittest.TestCase):
    def test_every_skill_packs_with_working_links(self):
        self.assertEqual(build_skills.names(), ["brief", "review", "setup", "trade", "what-if"])
        with tempfile.TemporaryDirectory() as tmp:
            for skill in build_skills.names():
                with self.subTest(skill=skill):
                    with zipfile.ZipFile(build_skills.build(skill, Path(tmp))) as zf:
                        contents = {n: zf.read(n) for n in zf.namelist()}
                    files = set(contents)
                    folder = f"tstack-{skill}"
                    self.assertTrue(all(n.startswith(folder + "/") for n in files))
                    for script in ("whatif.py", "levels.py", "render_chart.py", "relstrength.py", "save_mcp_screenshot.py"):
                        self.assertIn(f"{folder}/scripts/{script}", files)
                    skill_md = contents[f"{folder}/SKILL.md"].decode()
                    self.assertIn(f"name: {folder}\n", skill_md)
                    for name in (n for n in files if n.endswith(".md")):
                        base = PurePosixPath(name).parent
                        for target in LINK.findall(contents[name].decode()):
                            if re.match(r"[a-z]+:", target):
                                continue
                            parts = []
                            for part in (base / target).parts:
                                if part == "..":
                                    parts.pop()
                                elif part != ".":
                                    parts.append(part)
                            self.assertIn("/".join(parts), files, f"{name} -> {target}")


if __name__ == "__main__":
    unittest.main()
