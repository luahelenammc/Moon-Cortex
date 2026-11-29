<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Offline theme audit

Optional Python 3 standard-library tool reads local UTF-8 XML only; no network, embedded code execution, writes or blog mutation. Rejects DTD/entity declarations conservatively, limits size and reports SHA-256, XML kind and selected structural counts.

```sh
python reference/audit_theme.py inspect reference/fixtures/theme-before.xml
python reference/audit_theme.py compare reference/fixtures/theme-before.xml reference/fixtures/theme-after.xml
python -m unittest discover -s reference/tests -v
```

Run from module root. Compare detects changes to widget/section IDs, post body expression count and include topology; not semantic or visual equivalence. Intentional structural edits can produce nonzero compare; inspect and approve explicitly. Exit 0 selected checks pass, 1 structural drift, 2 input/parse error. Files and outputs stay local. Synthetic fixtures are not installable themes. See [QA](../docs/QA_AND_REGRESSION.md).
