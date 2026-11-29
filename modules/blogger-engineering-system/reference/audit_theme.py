# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Read-only bounded XML snapshot audit; no network or deployment."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

MAX_BYTES = 20 * 1024 * 1024
B = "http://www.google.com/2005/gml/b"
DATA = "http://www.google.com/2005/gml/data"
ATOM = "http://www.w3.org/2005/Atom"

def inspect(path: Path) -> dict:
    with path.open("rb") as stream:
        raw = stream.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("snapshot exceeds offline audit size limit")
    text = raw.decode("utf-8-sig")
    if re.search(r"<!\s*(?:DOCTYPE|ENTITY)\b", text, re.I):
        raise ValueError("DTD/entity declarations are not supported")
    root = ET.fromstring(text)
    def tagged(ns, name):
        return list(root.iter(f"{{{ns}}}{name}"))
    def ids(name):
        return dict(sorted(Counter(e.get("id", "") for e in tagged(B, name)).items()))
    includes = Counter((e.get("name", ""), e.get("data", "")) for e in tagged(B, "include"))
    includables = Counter(e.get("id", "") for e in tagged(B, "includable"))
    return {
        "sha256": hashlib.sha256(raw).hexdigest(), "size_bytes": len(raw),
        "kind": "atom" if root.tag == f"{{{ATOM}}}feed" else ("blogger-theme-like" if any(e.tag.startswith(f"{{{B}}}") for e in root.iter()) else "other-xml"),
        "root": root.tag, "widget_ids": ids("widget"), "section_ids": ids("section"),
        "post_body_expressions": len(tagged(DATA, "post.body")),
        "includes": sorted([name, data, count] for (name, data), count in includes.items()),
        "includables": dict(sorted(includables.items())),
        "atom_entries": len(tagged(ATOM, "entry")),
    }

def compare(before: dict, after: dict) -> dict:
    keys = ("kind", "root", "widget_ids", "section_ids", "post_body_expressions", "includes", "includables", "atom_entries")
    changes = {k: {"before": before[k], "after": after[k]} for k in keys if before[k] != after[k]}
    return {"selected_invariants_match": not changes, "changes": changes,
            "before_sha256": before["sha256"], "after_sha256": after["sha256"],
            "byte_identical": before["sha256"] == after["sha256"],
            "scope": "selected structural checks only; not Blogger or rendered QA"}

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inspect").add_argument("file", type=Path)
    p = sub.add_parser("compare")
    p.add_argument("before", type=Path)
    p.add_argument("after", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "inspect":
            result, code = inspect(args.file), 0
        else:
            result = compare(inspect(args.before), inspect(args.after))
            code = 0 if result["selected_invariants_match"] else 1
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return code
    except (OSError, UnicodeError, ValueError, ET.ParseError) as exc:
        print(f"audit input error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
