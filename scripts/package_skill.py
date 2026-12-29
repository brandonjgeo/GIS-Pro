#!/usr/bin/env python3
"""Validate the GIS Pro skill and package it as a zip for upload.

Usage:
    python3 scripts/package_skill.py            # writes dist/gis-pro.zip
    python3 scripts/package_skill.py --check    # validate only

The zip holds one folder, ``gis-pro/``, with ``SKILL.md`` inside. That is the
layout Claude (Plugins > Add > Upload plugin) and the Gemini app
(Customize > Skills > Create > Upload) both accept.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "gis-pro"
DIST_DIR = REPO_ROOT / "dist"

NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024


def read_frontmatter(skill_md: Path) -> dict[str, str]:
    """Return the ``name`` and ``description`` fields from SKILL.md frontmatter."""
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError(f"{skill_md} has no YAML frontmatter between --- lines")

    fields: dict[str, str] = {}
    current_key = None
    for line in match.group(1).splitlines():
        key_match = re.match(r"^([a-z_-]+):\s*(.*)$", line)
        if key_match:
            current_key, value = key_match.groups()
            fields[current_key] = "" if value in (">-", ">", "|", "|-") else value
        elif current_key and line.startswith(" "):
            fields[current_key] = f"{fields[current_key]} {line.strip()}".strip()
    return fields


def validate(skill_dir: Path) -> list[str]:
    """Return a list of problems with the skill folder; empty means valid."""
    problems = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"missing {skill_md}"]

    try:
        fields = read_frontmatter(skill_md)
    except ValueError as error:
        return [str(error)]

    name = fields.get("name", "")
    description = fields.get("description", "")
    if not NAME_PATTERN.match(name) or len(name) > MAX_NAME_LENGTH:
        problems.append(f"name {name!r} must be lowercase words joined by hyphens")
    if name != skill_dir.name:
        problems.append(f"name {name!r} must match folder name {skill_dir.name!r}")
    if not description:
        problems.append("description is empty")
    if len(description) > MAX_DESCRIPTION_LENGTH:
        problems.append(f"description is {len(description)} characters, over {MAX_DESCRIPTION_LENGTH}")
    if "<" in description or ">" in description:
        problems.append("description must not contain angle brackets")
    return problems


def package(skill_dir: Path, dist_dir: Path) -> Path:
    """Zip the skill folder so the archive's top folder is the skill name."""
    dist_dir.mkdir(exist_ok=True)
    archive = dist_dir / f"{skill_dir.name}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(skill_dir.rglob("*")):
            if path.is_file() and not path.name.startswith("."):
                zf.write(path, Path(skill_dir.name) / path.relative_to(skill_dir))
    return archive


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="validate without writing a zip")
    args = parser.parse_args()

    problems = validate(SKILL_DIR)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"ok: {SKILL_DIR.relative_to(REPO_ROOT)}/SKILL.md is valid")

    if not args.check:
        archive = package(SKILL_DIR, DIST_DIR)
        print(f"wrote {archive.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
