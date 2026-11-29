# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
import tempfile
import unittest
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_module_depth

class ModuleDepthTests(unittest.TestCase):
    def test_all_current_modules_pass_structural_guard(self):
        for module in sorted((ROOT / "modules").iterdir()):
            if module.is_dir():
                with self.subTest(module=module.name):
                    self.assertEqual([], check_module_depth.check_module(module))

    def test_shallow_operational_file_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT / "modules") as temp:
            module = Path(temp)
            (module / "DEMO_DIRECTOR.md").write_text("# Demo\n## First use\nTiny.\n", encoding="utf-8")
            (module / "README.md").write_text("[Start](DEMO_DIRECTOR.md)\n", encoding="utf-8")
            errors = check_module_depth.check_module(module)
            self.assertTrue(any("operational-document floor" in e for e in errors))

    def test_missing_local_route_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT / "modules") as temp:
            module = Path(temp)
            body = "# Demo\n" + ("Operational method detail. " * 50) + "\n[Missing](absent.md)\n"
            (module / "DEMO_DIRECTOR.md").write_text(body, encoding="utf-8")
            errors = check_module_depth.check_module(module)
            self.assertTrue(any("broken local Markdown target" in e for e in errors))

if __name__ == "__main__":
    unittest.main()
