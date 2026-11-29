# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Structural checks for the public Movie Engine method (not behavioral benchmarks)."""
import json
import re
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules" / "moon-movie-taste-engine"
SLUG = "moon-movie-taste-engine"
MODES = {
    "TASTE_CARTOGRAPHER", "DISCOVERY_ENGINE", "RATING_FORECASTER",
    "CRITICAL_LENS", "NARRATIVE_WAR_ROOM", "WATCHLIST_MANAGER",
}
METHODS = {
    "CINEMATIC_ONTOLOGY", "CONTRASTIVE_CALIBRATION", "TEMPORAL_TASTE",
    "CRITICAL_LENS_LIBRARY", "ORPHAN_EFFECTS_LEDGER", "NARRATIVE_MODELING",
    "IMPORT_RECONCILIATION", "INTERFACE_PATTERNS",
    "CINEMATIC_STATE", "EVIDENCE_AND_SPOILERS", "PRIVACY_AND_ADAPTERS", "REALITY_TEST",
}


class MovieMethodContract(unittest.TestCase):
    def test_canonical_entry_and_selective_routes(self):
        director = (MODULE / "MOVIE_DIRECTOR.md").read_text()
        readme = (MODULE / "README.md").read_text()
        changelog = (MODULE / "CHANGELOG.md").read_text()
        version = re.search(r"\*\*Version:\*\* (\S+)", director).group(1)
        self.assertIn(version, readme)
        self.assertIn("## " + version, changelog)
        self.assertIn("## First use", director)
        self.assertEqual(MODES, {p.stem for p in (MODULE / "modes").glob("*.md")})
        self.assertTrue(METHODS <= {p.stem for p in (MODULE / "docs").glob("*.md")})
        for mode in MODES:
            self.assertIn(f"modes/{mode}.md", director)
        for method in METHODS:
            self.assertTrue((MODULE / "docs" / (method + ".md")).is_file())
        self.assertIn("Complete transport is not complete attention", director)

    def test_module_relative_links(self):
        for p in MODULE.rglob("*.md"):
            for target in re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", p.read_text()):
                path = target.split("#", 1)[0]
                if not path or ":" in path or path.startswith("/"):
                    continue
                self.assertTrue((p.parent / path).resolve().exists(), (p, target))

    def test_synthetic_state_example_is_valid_json(self):
        state = (MODULE / "docs" / "CINEMATIC_STATE.md").read_text()
        raw = re.search(r"```json\n(.*?)\n```", state, re.S).group(1)
        sample = json.loads(raw)
        self.assertEqual("0.2", sample["schema_version"])
        works = {w["id"] for w in sample["works"]}
        ids = {e["id"] for e in sample["events"]}
        self.assertEqual(len(sample["events"]), len(ids))
        self.assertTrue(all(e["work_id"] in works for e in sample["events"]))
        self.assertEqual({"rating", "favorite"}, {e["category"] for e in sample["events"]})
        self.assertIsNone(sample["events"][0]["event_date"])

    def test_behavioral_case_inventory(self):
        suite = (MODULE / "docs" / "REALITY_TEST.md").read_text()
        ids = re.findall(r"^\| ([TDFCNWP]\d\d) \|", suite, re.M)
        self.assertGreaterEqual(len(ids), 30)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set("TDFCNWP"), {i[0] for i in ids})
        self.assertIn("not claims of observed model performance", suite)

    def test_transport_contains_entire_method(self):
        with zipfile.ZipFile(ROOT / "downloads" / (SLUG + ".zip")) as z:
            self.assertIsNone(z.testzip())
            expected = {SLUG + "/" + p.relative_to(MODULE).as_posix(): p.read_bytes()
                        for p in MODULE.rglob("*") if p.is_file()}
            self.assertEqual(set(expected), set(z.namelist()))
            for name, data in expected.items():
                self.assertEqual(data, z.read(name), name)
        with zipfile.ZipFile(ROOT / "downloads" / "skills" / (SLUG + ".zip")) as z:
            self.assertIsNone(z.testzip())
            names = set(z.namelist())
            self.assertIn(SLUG + "/SKILL.md", names)
            for p in MODULE.rglob("*.md"):
                self.assertIn(SLUG + "/references/" + p.relative_to(MODULE).as_posix(), names)


if __name__ == "__main__":
    unittest.main()
