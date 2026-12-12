#!/usr/bin/env python3
"""Validate skill directories, SKILL.md frontmatter, and public hygiene."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("missing opening YAML frontmatter '---'")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError("missing closing YAML frontmatter '---'")
    meta: dict[str, str] = {}
    for line in parts[0].splitlines()[1:]:
        line = line.strip()
        if not line:
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, parts[1].strip()


def main() -> int:
    dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not dirs:
        print("no skill directories found", file=sys.stderr)
        return 1
    errors = 0
    for d in dirs:
        skill_md = d / "SKILL.md"
        if not skill_md.is_file():
            print(f"FAIL {d.name}: missing SKILL.md", file=sys.stderr)
            errors += 1
            continue
        text = skill_md.read_text(encoding="utf-8")
        try:
            meta, body = parse_frontmatter(text)
            if meta.get("name") != d.name:
                raise ValueError(f"frontmatter name {meta.get('name')!r} != folder {d.name!r}")
            desc = meta.get("description", "")
            if not desc or len(desc) > 200:
                raise ValueError(f"description missing or >200 chars ({len(desc)})")
            if not re.search(r"^#\s+", body, re.M):
                raise ValueError("missing markdown H1 heading in body")
            if len(body) < 120:
                raise ValueError("skill body unexpectedly short")
            print(f"OK   {d.name}: {desc}")
        except ValueError as exc:
            print(f"FAIL {d.name}: {exc}", file=sys.stderr)
            errors += 1
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
