# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("audit_theme", ROOT / "audit_theme.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

class AuditTests(unittest.TestCase):
    def test_scoped_css_preserves_structure(self):
        before = audit.inspect(ROOT / "fixtures/theme-before.xml")
        after = audit.inspect(ROOT / "fixtures/theme-after.xml")
        self.assertEqual(before["kind"], "blogger-theme-like")
        self.assertEqual(before["post_body_expressions"], 1)
        self.assertTrue(audit.compare(before, after)["selected_invariants_match"])
        self.assertFalse(audit.compare(before, after)["byte_identical"])

    def test_removed_binding_is_detected(self):
        path = ROOT / "fixtures/theme-before.xml"
        with tempfile.TemporaryDirectory() as d:
            candidate = Path(d) / "candidate.xml"
            candidate.write_text(path.read_text().replace("<data:post.body/>", ""), encoding="utf-8")
            result = audit.compare(audit.inspect(path), audit.inspect(candidate))
            self.assertFalse(result["selected_invariants_match"])
            self.assertIn("post_body_expressions", result["changes"])

    def test_reject_malformed_or_dtd(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.xml"
            p.write_text("<a>", encoding="utf-8")
            self.assertEqual(audit.main(["inspect", str(p)]), 2)
            p.write_text('<!DOCTYPE a [<!ENTITY example "text">]><a/>', encoding="utf-8")
            self.assertEqual(audit.main(["inspect", str(p)]), 2)

    def test_atom_is_distinct(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "feed.xml"
            p.write_text('<feed xmlns="http://www.w3.org/2005/Atom"><entry/><entry/></feed>', encoding="utf-8")
            report = audit.inspect(p)
            self.assertEqual(report["kind"], "atom")
            self.assertEqual(report["atom_entries"], 2)

if __name__ == "__main__":
    unittest.main()
