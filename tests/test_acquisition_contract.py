# SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
# SPDX-License-Identifier: Apache-2.0
"""Expose standalone acquisition checks in repository discovery."""
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load_tests(loader,tests,pattern):
    path=ROOT/"modules/moon-acquisition-cortex/reference/tests/test_acquisition.py"
    spec=importlib.util.spec_from_file_location("acquisition_reference_tests",path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return loader.loadTestsFromModule(module)
