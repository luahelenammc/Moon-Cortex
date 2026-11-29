# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Run the module's self-contained audit checks from repository discovery."""
from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules" / "blogger-engineering-system"
def load_tests(loader, tests, pattern):
    return unittest.defaultTestLoader.discover(str(MODULE / "reference/tests"))
