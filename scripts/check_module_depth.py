#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Catch accidental stubs in operational module docs; not a prose quality score."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MIN_WORDS = 180
REQUIRED_SECTIONS = {
    "ACQUISITION_DIRECTOR.md": ("First use", "Route map", "Field reconstruction", "Decision loop", "Evidence and state", "Boundaries", "Exit receipt"),
    "BLOGGER_DIRECTOR.md": ("First use", "Route map", "Mutation contract", "Evidence and state", "Boundaries"),
}
EXEMPT_BASENAMES = {"README.md", "CHANGELOG.md"}
PLACEHOLDER = re.compile(r"\b(TODO|TBD|FIXME|lorem ipsum|coming soon|placeholder text)\b", re.I)
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w’'-]+\b", text, re.UNICODE))


def markdown_targets(path: Path, text: str):
    for raw in LINK.findall(text):
        target = raw.strip().split("#", 1)[0].split(" ", 1)[0]
        if not target or ":" in target or target.startswith("/"):
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            yield raw


def check_module(module: Path, min_words: int = DEFAULT_MIN_WORDS) -> list[str]:
    errors: list[str] = []
    if not module.is_dir():
        return [f"missing module directory: {module.relative_to(ROOT)}"]
    director_files = list(module.glob("*_DIRECTOR.md"))
    if not director_files:
        director_files = [p for p in module.glob("*.md") if p.name not in EXEMPT_BASENAMES]
    if len(director_files) != 1:
        errors.append(f"{module.name}: expected one canonical *_DIRECTOR.md entry; found {len(director_files)}")
    readme = module / "README.md"
    if readme.exists() and director_files:
        text = readme.read_text(encoding="utf-8")
        entry = director_files[0].name
        if entry not in text:
            errors.append(f"{readme.relative_to(ROOT)}: must link to canonical entry {entry}")
    operational = [p for p in module.rglob("*.md") if p.name not in EXEMPT_BASENAMES and "__pycache__" not in p.parts]
    if not operational:
        errors.append(f"{module.name}: no operational Markdown documents found")
    for path in operational:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        words = word_count(text)
        threshold = 100 if path.name in {p.name for p in director_files} else min_words
        if words < threshold:
            errors.append(f"{rel}: {words} words; operational-document floor is {threshold} (expand method or document a role-specific exception)")
        if PLACEHOLDER.search(text):
            errors.append(f"{rel}: placeholder marker or filler text found")
        for target in markdown_targets(path, text):
            errors.append(f"{rel}: broken local Markdown target: {target}")
        required = REQUIRED_SECTIONS.get(path.name, ())
        for section in required:
            if not re.search(r"^#{1,4}\s+" + re.escape(section) + r"\s*$", text, re.M | re.I):
                errors.append(f"{rel}: required section missing: {section}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module", help="one module directory name; defaults to every modules/* directory")
    parser.add_argument("--min-words", type=int, default=DEFAULT_MIN_WORDS, help="minimum words for operational guides (default: 180)")
    args = parser.parse_args(argv)
    modules = [ROOT / "modules" / args.module] if args.module else sorted(p for p in (ROOT / "modules").iterdir() if p.is_dir())
    errors = [error for module in modules for error in check_module(module, args.min_words)]
    if errors:
        print("Module depth check failed:", file=sys.stderr)
        print("\n".join(f"- {error}" for error in errors), file=sys.stderr)
        return 1
    print(f"OK module depth structure ({len(modules)} module(s)); this is a stub/link guard, not a quality score")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
