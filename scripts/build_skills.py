"""Package tstack's skills as claude.ai account-skill ZIPs.

    python scripts/build_skills.py [--out dist]

The skills under skills/ are the single source. Claude Code loads them through
the plugin; this script packs the same folders for the Claude phone, desktop and
web apps. Each ZIP holds one folder named tstack-<skill> with the skill, plus
the shared rules, playbooks and scripts it links to. Relative links are
rewritten to the packed layout, and the skill is renamed tstack-<skill> so it
does not collide with other account skills.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
BUNDLED = (
    "shared",
    "playbooks",
    "scripts/whatif.py",
    "scripts/levels.py",
    "scripts/render_chart.py",
    "scripts/relstrength.py",
    "scripts/save_mcp_screenshot.py",
)
LINK = re.compile(r"\]\(([^)\s#]+)((?:#[^)]*)?)\)")
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def names() -> list[str]:
    return sorted(p.parent.name for p in SKILLS.glob("*/SKILL.md"))


def packed_path(repo_path: Path, skill: str) -> Path:
    """Where a repository file sits inside the packed skill folder."""
    rel = repo_path.relative_to(ROOT)
    if rel.parts[:2] == ("skills", skill):
        return Path(*rel.parts[2:])
    if rel.parts[0] == "skills":
        raise ValueError(f"links into another skill: {rel}")
    if rel.parts[0] in {"shared", "playbooks", "scripts"}:
        return rel
    raise ValueError(f"links outside the bundled files: {rel}")


def rewrite(text: str, source: Path, skill: str) -> str:
    here = packed_path(source, skill).parent

    def fix(match: re.Match) -> str:
        target, anchor = match.groups()
        if re.match(r"[a-z]+:", target):
            return match.group(0)
        resolved = (source.parent / target).resolve()
        if not resolved.exists():
            raise ValueError(f"{source.relative_to(ROOT)} links to missing {target}")
        new = os.path.relpath(packed_path(resolved, skill), here or ".").replace(os.sep, "/")
        return f"]({new}{anchor})"

    text = LINK.sub(fix, text)
    return re.sub(r"`(" + "|".join(map(re.escape, names())) + r")` skill", r"`tstack-\1` skill", text)


def check_front(text: str) -> None:
    front = FRONT.match(text)
    if not front:
        raise ValueError("SKILL.md has no frontmatter")
    fields = dict(line.split(": ", 1) for line in front.group(1).splitlines() if ": " in line)
    if not re.fullmatch(r"[a-z0-9-]{1,64}", fields.get("name", "")):
        raise ValueError("name must be lowercase letters, digits and hyphens, at most 64")
    if not 0 < len(fields.get("description", "")) <= 1024:
        raise ValueError("description must be 1 to 1024 characters")


def build(skill: str, out: Path) -> Path:
    folder = f"tstack-{skill}"
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / folder
        shutil.copytree(SKILLS / skill, stage)
        items = BUNDLED
        if skill == "brief":
            items += ("scripts/check_brief_chart.py",)
        for item in items:
            src, dst = ROOT / item, stage / item
            dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if src.is_dir() else shutil.copy2)(src, dst)
        for md in stage.rglob("*.md"):
            rel = md.relative_to(stage)
            origin = SKILLS / skill / rel
            if not origin.exists():
                origin = ROOT / rel
            text = rewrite(md.read_text(encoding="utf-8"), origin, skill)
            if rel == Path("SKILL.md"):
                text = re.sub(r"^name: .*$", f"name: {folder}", text, count=1, flags=re.M)
                check_front(text)
            md.write_text(text, encoding="utf-8", newline="\n")
        out.mkdir(parents=True, exist_ok=True)
        archive = out / f"{folder}.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    zf.write(path, path.relative_to(stage.parent).as_posix())
    return archive


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    out = parser.parse_args().out
    for skill in names():
        print(build(skill, out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
