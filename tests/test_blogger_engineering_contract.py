# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Run the module's self-contained audit checks from repository discovery."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules" / "blogger-engineering-system"

def load_tests(loader, tests, pattern):
    path = MODULE / "reference/tests/test_audit_theme.py"
    spec = importlib.util.spec_from_file_location("blogger_reference_audit_tests", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return loader.loadTestsFromModule(module)
