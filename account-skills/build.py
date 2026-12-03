"""Build the claude.ai account-skill ZIP for tstack-journal.

    python account-skills/build.py [--out dist]

The skill folder holds only what is specific to it. The playbook and the
what-if engine are copied in from the plugin at build time, so there is one
source for each. The ZIP has the skill folder at its root, as claude.ai expects.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "account-skills" / "tstack-journal"
SHARED = {
    "playbooks/ict-models-b-a-v1.md": ROOT / "playbooks" / "ict-models-b-a-v1.md",
    "scripts/whatif.py": ROOT / "scripts" / "whatif.py",
}
LINK = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")


def check(folder: Path) -> None:
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not front:
        raise SystemExit("SKILL.md has no frontmatter")
    fields = dict(line.split(": ", 1) for line in front.group(1).splitlines())
    if not re.fullmatch(r"[a-z0-9-]{1,64}", fields.get("name", "")):
        raise SystemExit("name must be lowercase letters, digits and hyphens, at most 64")
    if not 0 < len(fields.get("description", "")) <= 1024:
        raise SystemExit("description must be 1 to 1024 characters")
    for md in folder.rglob("*.md"):
        for target in LINK.findall(md.read_text(encoding="utf-8")):
            if target.startswith("http"):
                continue
            if not (md.parent / target).resolve().exists():
                raise SystemExit(f"{md.relative_to(folder)} links to missing {target}")


def build(out: Path) -> Path:
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / SKILL.name
        shutil.copytree(SKILL, stage)
        for rel, src in SHARED.items():
            (stage / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, stage / rel)
        check(stage)
        out.mkdir(parents=True, exist_ok=True)
        archive = out / f"{SKILL.name}.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    zf.write(path, path.relative_to(stage.parent).as_posix())
    return archive


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    archive = build(parser.parse_args().out)
    print(archive)
    return 0


if __name__ == "__main__":
    sys.exit(main())
