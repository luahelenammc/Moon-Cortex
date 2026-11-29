# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Synthetic regression tests for the offline Blogger XML audit."""
from pathlib import Path
import importlib.util
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("audit_theme", ROOT / "audit_theme.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
FIXTURES = ROOT / "fixtures"


class AuditThemeTests(unittest.TestCase):
    def test_classifies_blogger_theme_and_inventories_widgets(self):
        report = audit.inspect(FIXTURES / "theme-before.xml")
        self.assertEqual(report["kind"], "blogger-theme-like")
        self.assertEqual(report["counts"]["widgets"], 1)
        self.assertEqual(report["counts"]["post_body_expressions"], 1)
        self.assertEqual(report["widgets"][0]["id"], "Blog1")
        self.assertEqual(report["widgets"][0]["includable_ids"], ["main", "post"])
        self.assertEqual(report["errors"], [])

    def test_css_only_change_preserves_selected_structure(self):
        before = audit.inspect(FIXTURES / "theme-before.xml")
        after = audit.inspect(FIXTURES / "theme-after.xml")
        result = audit.compare(before, after)
        self.assertTrue(result["selected_invariants_match"])
        self.assertFalse(result["byte_identical"])

    def test_removed_post_body_expression_is_detected(self):
        source = (FIXTURES / "theme-before.xml").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "candidate.xml"
            candidate.write_text(source.replace("<data:post.body/>", ""), encoding="utf-8")
            result = audit.compare(audit.inspect(FIXTURES / "theme-before.xml"), audit.inspect(candidate))
        self.assertFalse(result["selected_invariants_match"])
        self.assertIn("post_body_expressions", result["changes"])

    def test_unresolved_include_is_an_error(self):
        report = audit.inspect(FIXTURES / "theme-broken-include.xml")
        self.assertTrue(any("include target not found" in item for item in report["errors"]))
        self.assertFalse(audit.lint(report)["ok"])

    def test_duplicate_widget_ids_are_an_error(self):
        source = (FIXTURES / "theme-before.xml").read_text(encoding="utf-8")
        duplicate = source.replace(
            "</b:section>",
            '<b:widget id="Blog1" type="Blog"><b:includable id="main"/></b:widget></b:section>',
        )
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "duplicate.xml"
            candidate.write_text(duplicate, encoding="utf-8")
            report = audit.inspect(candidate)
        self.assertTrue(any("duplicate Blogger widget id" in item for item in report["errors"]))

    def test_missing_main_includable_is_a_warning(self):
        source = (FIXTURES / "theme-before.xml").read_text(encoding="utf-8")
        changed = source.replace('<b:includable id="main"><b:include name="post" data="p"/></b:includable>', "")
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "missing-main.xml"
            candidate.write_text(changed, encoding="utf-8")
            report = audit.inspect(candidate)
        self.assertTrue(any("no main includable" in item for item in report["warnings"]))

    def test_atom_feed_is_not_classified_as_theme(self):
        report = audit.inspect(FIXTURES / "feed.atom")
        self.assertEqual(report["kind"], "atom")
        self.assertEqual(report["counts"]["atom_entries"], 2)
        self.assertEqual(report["counts"]["widgets"], 0)

    def test_rejects_dtd_and_entity_declarations(self):
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "dtd.xml"
            candidate.write_text(
                '<!DOCTYPE a [<!ENTITY x "unsafe">]><a>&x;</a>',
                encoding="utf-8",
            )
            with self.assertRaises(audit.AuditInputError):
                audit.inspect(candidate)

    def test_rejects_malformed_xml(self):
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "bad.xml"
            candidate.write_text("<html><body></html>", encoding="utf-8")
            with self.assertRaises(audit.AuditInputError):
                audit.inspect(candidate)

    def test_rejects_oversized_input(self):
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "large.xml"
            candidate.write_bytes(b" " * (audit.MAX_BYTES + 1))
            with self.assertRaises(audit.AuditInputError):
                audit.inspect(candidate)

    def test_invalid_widget_id_is_reported_as_warning(self):
        source = (FIXTURES / "theme-before.xml").read_text(encoding="utf-8")
        changed = source.replace('id="Blog1"', 'id="Blog-1"')
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "invalid-id.xml"
            candidate.write_text(changed, encoding="utf-8")
            report = audit.inspect(candidate)
        self.assertTrue(any("outside letters/digits" in item for item in report["warnings"]))

    def test_section_non_widget_child_is_reported(self):
        source = (FIXTURES / "theme-before.xml").read_text(encoding="utf-8")
        changed = source.replace('<b:widget id="Blog1"', '<div class="custom"></div><b:widget id="Blog1"')
        with tempfile.TemporaryDirectory() as directory:
            candidate = Path(directory) / "section-child.xml"
            candidate.write_text(changed, encoding="utf-8")
            report = audit.inspect(candidate)
        self.assertTrue(any("direct non-widget children" in item for item in report["warnings"]))


if __name__ == "__main__":
    unittest.main()
