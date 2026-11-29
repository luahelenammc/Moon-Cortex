<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Change-set contract and private execution records

A production change should be reviewable before it is applied and auditable after it is applied. The change-set contract separates intent, authority, baseline, patch, invariants, acceptance and rollback. It is a private operational record, not a public changelog.

## 1. Why the contract exists

A prose request may say “make the article controls match each post's banner.” That does not define the target blog, theme revision, article set, token precedence, navigation boundary, fallback color, route coverage or rollback. A change set turns that request into a bounded operation without pretending that every field must be collected from the user before useful work can begin.

The schema is a planning and audit structure. It does not authorize a write. Authorization must come from the owner or an already valid delegated mandate and must match the exact mutation being performed.

## 2. Core fields

| Field | Purpose | Example |
|---|---|---|
| change_id | Stable operation identity | synthetic-2026-001 |
| target | Blog and artifact identity | private blog locator and theme XML |
| baseline | Fresh source, timestamp and digest | theme backup SHA-256 |
| scope | Exact routes, widgets, posts or selectors | article title and expand button |
| authorization | Allowed and prohibited mutations | theme CSS only |
| invariants | What must not change | post bodies, widget IDs, URLs |
| patches | Bounded changes with preconditions | one unique CSS token replacement |
| acceptance | Static, preview, readback and route checks | index + permalink + mobile |
| rollback | Known-good artifact and route | pre-change theme export |
| status | Current lifecycle state | candidate_built |

## 3. Patch preconditions

Each patch should identify:
- source path or artifact;
- exact selector, element, widget, post ID or unique anchor;
- expected number of matches;
- expected source digest or revision;
- operation type;
- intended replacement;
- invariants affected;
- validation checks;
- reverse patch or rollback artifact.

If the expected anchor count is zero or greater than one, do not widen the replacement automatically. Reinspect the current source and create a new candidate.

## 4. Status lifecycle

Suggested statuses:
- draft;
- baseline_verified;
- candidate_built;
- static_validated;
- preview_observed;
- authorized_to_apply;
- applied;
- readback_verified;
- rendered_verified;
- accepted;
- blocked;
- rolled_back;
- applied_unverified.

A change can move backward when new evidence invalidates an earlier check. For example, a concurrent edit can invalidate the baseline and return the operation to baseline reconciliation.

## 5. Private data and public schema

The JSON schemas in this module contain only field names and synthetic examples. Actual blog IDs, post IDs, owner emails, backup digests, theme contents, post bodies and execution journals remain private. Do not commit a populated private change set to a public repository.

The change-set schema is in [schemas/change-set.schema.json](../schemas/change-set.schema.json). The post migration schema is in [schemas/post-migration.schema.json](../schemas/post-migration.schema.json). These schemas are documentation and machine-readable contracts; the offline XML auditor does not execute them or authorize mutations.

## 6. Minimal record example

~~~json
{
  "schema_version": "1.0",
  "change_id": "synthetic-2026-001",
  "target": {
    "artifact_type": "theme_xml",
    "blog_locator_private": "private-owner-only"
  },
  "baseline": {
    "sha256": "replace-with-real-digest",
    "retrieved_at": "2026-11-29T18:00:00-03:00"
  },
  "scope": {
    "routes": ["index", "item"],
    "mutations": ["css_token"]
  },
  "authorization": {
    "status": "explicit",
    "allowed": ["theme_css"],
    "prohibited": ["post_body", "publish", "delete"]
  },
  "invariants": ["widget_ids", "post_bodies", "permalinks"],
  "patches": [],
  "acceptance": [],
  "rollback": {
    "artifact": "pre-change-theme-backup",
    "verified": false
  },
  "status": "candidate_built"
}
~~~

This is a shape example only. The locator and digest are placeholders, not usable values.

## 7. Acceptance and closeout

The change set closes only when every required acceptance check has a result, the actual saved state is known, and any unresolved checks are explicitly blocked or waived by the owner. A successful write with incomplete readback remains applied_unverified. A preview failure does not become a pass because the candidate parsed. A sampled route does not establish exhaustive record coverage.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
