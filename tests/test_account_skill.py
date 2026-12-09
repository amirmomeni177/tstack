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

    def test_packed_brief_has_one_six_bullet_default_and_offline_interview(self):
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(build_skills.build("brief", Path(tmp))) as bundle:
                def read(name):
                    return bundle.read("tstack-brief/" + name).decode()
                main = read("SKILL.md")
                self.assertIn("shared/playbook-loading.md#briefing-readiness", main)
                self.assertIn("## Briefing readiness", read("shared/playbook-loading.md"))
                self.assertIn("## Strategy interview", read("shared/playbook-template.md"))
                presentation = read("references/briefing-presentation.md")
                default = presentation.split("## Full only")[0]
                bullets = [line for line in default.splitlines() if line.startswith("- ")]
                self.assertEqual([line.split()[1] for line in bullets],
                                 ["📊", "📰", "🥇", "📈", "🎯", "🖼️"])
                for line in bullets[3:5]:
                    self.assertEqual(re.findall(r"#\d+", line), ["#1", "#2"])
                self.assertIn("No Trade", default)
                self.assertIn("Visual briefing incomplete", default)


if __name__ == "__main__":
    unittest.main()
