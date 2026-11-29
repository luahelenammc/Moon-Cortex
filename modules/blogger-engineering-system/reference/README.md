<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Offline Blogger theme audit helper

The audit helper is an optional, read-only Python 3 standard-library utility. It parses a local XML artifact and reports a bounded inventory of Blogger structures, selected invariants, suspicious references and a SHA-256 digest. It does not connect to Blogger, read a browser session, execute JavaScript, mutate the theme, validate platform-specific settings or prove that a page renders correctly.

## Commands

Run from the module root:

~~~sh
python reference/audit_theme.py inspect reference/fixtures/theme-before.xml
python reference/audit_theme.py lint reference/fixtures/theme-before.xml
python reference/audit_theme.py compare reference/fixtures/theme-before.xml reference/fixtures/theme-after.xml
python -m unittest discover -s reference/tests -v
~~~

The inspect command prints a JSON report. The lint command returns a nonzero exit status when structural errors are found. The compare command checks selected structural invariants and reports changed fields. A CSS-only edit can produce different bytes while preserving the selected structure.

## Safety and limits

- Reads only the supplied local file.
- Enforces a maximum file size.
- Rejects DTD and entity declarations before parsing.
- Does not fetch external entities, scripts, stylesheets or URLs.
- Does not evaluate Blogger expressions or JavaScript.
- Does not rewrite, normalize or save the source.
- Reports warnings separately from structural errors.
- Uses namespace URIs rather than assuming that a particular prefix is semantically meaningful.
- Does not prove Blogger accepts the template.

The audit is deliberately conservative. A warning is a request for inspection, not proof that a template is invalid. Some valid themes may use constructs the helper does not understand. A clean report is not a certification of theme compatibility.

## Report fields

The report includes the input digest and size; root and artifact classification; counts of sections, widgets, skins, includables, includes, conditionals, loops, post-body expressions, scripts and styles; widget/section identities; include targets; external script and stylesheet references; errors; warnings; and a selected structural signature.

The comparison checks selected invariants such as widget/section IDs, widget type/settings, includable and include topology, post-body expression count and skin count. It does not compare every attribute, CSS rule, JavaScript branch, Blogger setting or rendered output.

## Suggested workflow

1. Preserve the original file and calculate its digest.
2. Run inspect and lint on the baseline.
3. Make a separate candidate copy.
4. Run inspect and lint on the candidate.
5. Run compare and review every structural difference.
6. Use the report as one input to human review, not as the final acceptance decision.
7. After a production write, export the live theme again and repeat the checks.

The canonical operational process is in [Blogger Director](../BLOGGER_DIRECTOR.md). See [Theme Engineering](../docs/THEME_ENGINEERING.md) and [QA](../docs/QA_AND_REGRESSION.md).


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
