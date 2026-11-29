# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Read-only, bounded structural audit for local Blogger XML / Atom artifacts.

No network, browser state, code execution or source mutation. A clean report
covers only the explicitly listed structural checks, not Blogger acceptance.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from typing import Any

MAX_BYTES = 25 * 1024 * 1024
BLOGGER = "http://www.google.com/2005/gml/b"
DATA = "http://www.google.com/2005/gml/data"
ATOM = "http://www.w3.org/2005/Atom"
ID_RE = re.compile(r"^[A-Za-z0-9]+$")
DTD_RE = re.compile(r"<!\s*(?:DOCTYPE|ENTITY)\b", re.I)
URL_RE = re.compile(r"^(?:https?:)?//", re.I)


class AuditInputError(ValueError):
    """The supplied file cannot safely be audited."""


def _read_xml(path: Path) -> tuple[bytes, ET.Element]:
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise AuditInputError(str(exc)) from exc
    if len(raw) > MAX_BYTES:
        raise AuditInputError(f"file exceeds {MAX_BYTES} byte limit")
    try:
        source = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise AuditInputError("input must be UTF-8 or UTF-8 with BOM") from exc
    if DTD_RE.search(source):
        raise AuditInputError("DTD/entity declarations are rejected by this offline audit")
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    try:
        root = ET.fromstring(source, parser=parser)
    except ET.ParseError as exc:
        raise AuditInputError(f"XML parse error: {exc}") from exc
    return raw, root


def _tag(namespace: str, local: str) -> str:
    return f"{{{namespace}}}{local}"


def _elements(root: ET.Element, namespace: str, local: str) -> list[ET.Element]:
    return list(root.iter(_tag(namespace, local)))


def _count(root: ET.Element, namespace: str, local: str) -> int:
    return len(_elements(root, namespace, local))


def _duplicates(values: list[str]) -> list[str]:
    counts = Counter(value for value in values if value)
    return sorted(value for value, count in counts.items() if count > 1)


def inspect(path: Path) -> dict[str, Any]:
    raw, root = _read_xml(path)
    sections = _elements(root, BLOGGER, "section")
    widgets = _elements(root, BLOGGER, "widget")
    skins = _elements(root, BLOGGER, "skin")
    atom_entries = _elements(root, ATOM, "entry")
    is_atom = root.tag in {_tag(ATOM, "feed"), _tag(ATOM, "entry")}
    is_blogger = bool(sections or widgets or skins)

    errors: list[str] = []
    warnings: list[str] = []
    section_ids = [node.get("id", "") for node in sections]
    widget_ids = [node.get("id", "") for node in widgets]

    for duplicate in _duplicates(section_ids):
        errors.append(f"duplicate Blogger section id: {duplicate}")
    for duplicate in _duplicates(widget_ids):
        errors.append(f"duplicate Blogger widget id: {duplicate}")

    for index, value in enumerate(section_ids):
        if not value:
            errors.append(f"section[{index}] has no id")
        elif not ID_RE.fullmatch(value):
            warnings.append(f"section[{index}] id contains characters outside letters/digits: {value}")

    widget_inventory: list[dict[str, Any]] = []
    include_topology: list[dict[str, Any]] = []
    for index, widget in enumerate(widgets):
        widget_id = widget.get("id", "")
        widget_type = widget.get("type", "")
        if not widget_id:
            errors.append(f"widget[{index}] has no id")
        elif not ID_RE.fullmatch(widget_id):
            warnings.append(f"widget {widget_id} id contains characters outside letters/digits")
        if not widget_type:
            warnings.append(f"widget {widget_id or index} has no type")

        includables = list(widget.iter(_tag(BLOGGER, "includable")))
        includes = list(widget.iter(_tag(BLOGGER, "include")))
        includable_ids = [node.get("id", "") for node in includables]
        for duplicate in _duplicates(includable_ids):
            errors.append(f"widget {widget_id or index} has duplicate includable id: {duplicate}")
        if "main" not in includable_ids:
            warnings.append(f"widget {widget_id or index} has no main includable in inspected XML")

        available = {value for value in includable_ids if value}
        include_records = []
        for include in includes:
            name = include.get("name", "")
            record = {
                "name": name,
                "data": include.get("data"),
                "cond": include.get("cond"),
            }
            include_records.append(record)
            if not name:
                errors.append(f"widget {widget_id or index} has include without name")
            elif name not in available:
                errors.append(f"widget {widget_id or index} include target not found: {name}")

        widget_inventory.append({
            "id": widget_id,
            "type": widget_type,
            "pageType": widget.get("pageType"),
            "mobile": widget.get("mobile"),
            "locked": widget.get("locked"),
            "includable_ids": includable_ids,
            "includes": include_records,
        })
        include_topology.append({
            "widget_id": widget_id,
            "includables": sorted(includable_ids),
            "includes": sorted(
                (item["name"], item["data"] or "", item["cond"] or "")
                for item in include_records
            ),
        })

    section_inventory = []
    for index, section in enumerate(sections):
        children = [
            child for child in list(section)
            if child.tag is not ET.Comment
        ]
        non_widgets = [
            child.tag for child in children
            if child.tag != _tag(BLOGGER, "widget")
        ]
        if non_widgets:
            warnings.append(
                f"section {section.get('id') or index} has direct non-widget children"
            )
        section_inventory.append({
            "id": section.get("id"),
            "class": section.get("class"),
            "widget_ids": [
                child.get("id", "") for child in children
                if child.tag == _tag(BLOGGER, "widget")
            ],
            "non_widget_child_count": len(non_widgets),
        })

    scripts = list(root.iter("script"))
    styles = list(root.iter("style"))
    links = list(root.iter("link"))
    external_scripts = sorted(
        node.get("src", "") for node in scripts if node.get("src")
    )
    stylesheet_links = sorted(
        node.get("href", "") for node in links
        if node.get("href") and (node.get("rel", "").lower() in {"stylesheet", "preload"})
    )
    css_imports = 0
    for style in styles:
        text = "".join(style.itertext())
        css_imports += len(re.findall(r"@import\b", text, re.I))

    kind = "atom" if is_atom else ("blogger-theme-like" if is_blogger else "other-xml")
    signature = {
        "kind": kind,
        "root": root.tag,
        "section_ids": sorted(section_ids),
        "widget_ids": sorted(widget_ids),
        "widget_inventory": widget_inventory,
        "include_topology": include_topology,
        "skin_count": len(skins),
        "post_body_expressions": _count(root, DATA, "post.body"),
        "atom_entries": len(atom_entries),
    }

    return {
        "sha256": hashlib.sha256(raw).hexdigest(),
        "size_bytes": len(raw),
        "kind": kind,
        "root": root.tag,
        "counts": {
            "sections": len(sections),
            "widgets": len(widgets),
            "skins": len(skins),
            "includables": _count(root, BLOGGER, "includable"),
            "includes": _count(root, BLOGGER, "include"),
            "ifs": _count(root, BLOGGER, "if"),
            "loops": _count(root, BLOGGER, "loop"),
            "evals": _count(root, BLOGGER, "eval"),
            "withs": _count(root, BLOGGER, "with"),
            "post_body_expressions": _count(root, DATA, "post.body"),
            "scripts": len(scripts),
            "styles": len(styles),
            "atom_entries": len(atom_entries),
            "css_imports": css_imports,
        },
        "sections": section_inventory,
        "widgets": widget_inventory,
        "external_scripts": external_scripts,
        "stylesheet_links": stylesheet_links,
        "errors": errors,
        "warnings": warnings,
        "structural_signature": signature,
        "scope": "selected offline structural checks only; not Blogger validation or rendered QA",
    }


def lint(report: dict[str, Any]) -> dict[str, Any]:
    return {
        "ok": not report["errors"],
        "error_count": len(report["errors"]),
        "warning_count": len(report["warnings"]),
        "errors": report["errors"],
        "warnings": report["warnings"],
        "sha256": report["sha256"],
        "scope": report["scope"],
    }


def compare(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    left = before["structural_signature"]
    right = after["structural_signature"]
    keys = (
        "kind", "root", "section_ids", "widget_ids", "widget_inventory",
        "include_topology", "skin_count", "post_body_expressions", "atom_entries",
    )
    changes = {
        key: {"before": left[key], "after": right[key]}
        for key in keys if left[key] != right[key]
    }
    return {
        "selected_invariants_match": not changes,
        "changes": changes,
        "before_sha256": before["sha256"],
        "after_sha256": after["sha256"],
        "byte_identical": before["sha256"] == after["sha256"],
        "scope": "selected structural comparison only; inspect every intentional difference",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    inspect_parser = sub.add_parser("inspect")
    inspect_parser.add_argument("file", type=Path)
    lint_parser = sub.add_parser("lint")
    lint_parser.add_argument("file", type=Path)
    compare_parser = sub.add_parser("compare")
    compare_parser.add_argument("before", type=Path)
    compare_parser.add_argument("after", type=Path)
    args = parser.parse_args(argv)

    try:
        if args.command == "inspect":
            result = inspect(args.file)
            code = 0
        elif args.command == "lint":
            result = lint(inspect(args.file))
            code = 0 if result["ok"] else 1
        else:
            result = compare(inspect(args.before), inspect(args.after))
            code = 0 if result["selected_invariants_match"] else 1
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return code
    except AuditInputError as exc:
        print(f"audit input error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
