<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Applied Module Depth Checklist

Copy this checklist into the module's release notes or completeness record and replace every bracketed value. Governed by [Moon Cortex Module Design Contract](../docs/MODULE_DESIGN_CONTRACT.md#methodological-depth-gate-for-every-new-module).

## Identity and authority

- [ ] Domain responsibility: [what this module uniquely does]
- [ ] Canonical operational entry: [path]
- [ ] Human browse surface: [path or rationale for omission]
- [ ] User-owned state and privacy boundary: [description]
- [ ] Evidence class for each public claim: [architecture / synthetic / measured / external]

## Route-to-artifact matrix

| User route | Canonical guide | Required procedure and decision rules | Worked synthetic case | Failure/recovery | Acceptance evidence | State |
|---|---|---|---|---|---|---|
| [route] | [file] | [what the reader can actually do] | [case/path] | [symptom and fallback] | [observable check and limit] | [complete / waived with reason] |

Add one row for every advertised route. Every advertised route must resolve to an operational guide or the canonical entry itself. A waived row requires a reason and reviewer.

## Depth review

- [ ] Purpose, scope, authority, prerequisites and non-goals are concrete.
- [ ] Inputs, provenance, freshness, assumptions and state ownership are defined.
- [ ] Procedures contain ordered actions, decision branches, outputs and stop conditions.
- [ ] Examples exercise realistic decisions and include expected results and limits.
- [ ] Failure modes distinguish symptoms from causes and include safe recovery.
- [ ] QA defines acceptance criteria, coverage and evidence limits.
- [ ] External capability, compatibility and human-action requirements are explicit.
- [ ] No operational child is merely a short summary or placeholder.
- [ ] Concise README, changelog, schema and generated artifacts are classified by role, not padded.
- [ ] `python scripts/check_module_depth.py --module <module-slug>` passes.
- [ ] Package build/check, applicable tests, link checks and CI pass.
- [ ] A human reviewer has inspected method quality; the automated check is not treated as a quality score.

## Release receipt

- Module version/state: [value]
- Files and routes reviewed: [count/list]
- Checks and results: [commands/results]
- Known limits and unverified claims: [list]
- Reviewer and date: [name/date]
