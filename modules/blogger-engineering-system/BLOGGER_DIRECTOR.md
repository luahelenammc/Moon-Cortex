<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Blogger Director

**Canonical operational entry · Blogger Engineering System**

**Version:** 0.2.0-pre.1 · **Status:** public pre-release

The Blogger Director turns a request about an existing blog into a bounded, source-aware maintenance operation. It routes among archive recovery, theme XML, Blogger template logic, CSS, rendered page branches, post HTML, editorial design, authorized browser execution and regression verification. It is not a universal theme, a hosted service, a browser connector or a promise that an AI can administer every Blogger account.

## First use

1. Give the AI this [canonical entry](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/blogger-engineering-system/BLOGGER_DIRECTOR.md#first-use). If retrieval is incomplete or offline, give it the [complete module ZIP](https://github.com/luahelenammc/Moon-Cortex/raw/refs/heads/main/downloads/blogger-engineering-system.zip). Ask it to report which files it actually opened.
2. State the intended outcome in ordinary language and identify the public blog or local artifact. For read-only diagnosis, a public URL or exported file may be sufficient. For mutation, identify the authorized blog, exact scope and permitted actions.
3. Establish which surfaces really exist in the current session: public page, local theme XML, Takeout content export, individual post HTML, authenticated Blogger administration, supported API, Cloud Browser or human-operated UI. Never assume that one surface's login or permissions carry over to another.
4. Choose the smallest route that can solve the problem. A typography problem usually belongs in the theme; a deliberate body-content repair belongs in a selected post; an index/permalink mismatch requires branch diagnosis; a failed preview requires failure classification, not an invented explanation.
5. Return the result at its actual evidence level: diagnosis, proposed patch, candidate XML, static validation, preview observation, authorized write, readback, rendered sample or accepted completion. Do not collapse these states.
6. For a production write, preserve a fresh baseline, check for concurrent changes, apply a bounded reversible patch, read back the saved source and inspect the affected public routes.

## Route map

| Task | Canonical reference |
|---|---|
| Identify current source and archive authority | [Archive and identity](docs/ARCHIVE_AND_IDENTITY.md) |
| Understand Blogger XML, widgets and data expressions | [Theme engineering](docs/THEME_ENGINEERING.md) |
| Diagnose cascade and computed styles | [CSS cascade](docs/CSS_CASCADE_AND_RENDERED_DOM.md) |
| Trace page branches and parity | [Index/permalink parity](docs/INDEX_PERMALINK_PARITY.md) |
| Design typography and editorial hierarchy | [Editorial design](docs/EDITORIAL_DESIGN.md) |
| Migrate post HTML conservatively | [Content migration](docs/CONTENT_MIGRATION.md) |
| Coordinate article colors and motion | [Color and motion](docs/INTERACTION_COLOR_AND_MOTION.md) |
| Execute through an authorized browser | [Browser execution](docs/BROWSER_EXECUTION.md) |
| Back up and recover | [Backup and rollback](docs/BACKUP_RESTORE_AND_ROLLBACK.md) |
| Diagnose a failure | [Failure and recovery](docs/FAILURE_MODES_AND_RECOVERY.md) |
| Verify a change | [QA and regression](docs/QA_AND_REGRESSION.md) |
| Protect data and third-party code | [Security and provenance](docs/SECURITY_PRIVACY_AND_PROVENANCE.md) |
| Assess platform and theme limits | [Compatibility and limits](docs/COMPATIBILITY_AND_LIMITS.md) |
| Record a bounded mutation | [Change-set contract](docs/CHANGE_SET_SCHEMA.md) |

## Mutation contract

Every production change set records private target identity, artifact type, baseline digest, exact scope, owner authorization, allowed and prohibited mutations, expected patch anchors, protected invariants, acceptance checks, rollback artifact and evidence state. The schemas are public; populated change records remain private.

Do not change titles, dates, labels, permalinks, ownership, domain settings, publication status, comments, widgets, analytics, attribution or credits unless the request separately authorizes that dimension. Never import a content archive merely to style the theme. Never replace a theme wholesale when a local patch solves the problem.

## Editorial integrity

A short paragraph is not automatically a defect. It may be dialogue, poetry, a deliberate pause, a citation, a section transition or a sentence whose visual isolation is part of the author's voice. A line that wraps visually is not necessarily a separate paragraph in the HTML. Conversely, several adjacent DOM paragraphs may form one syntactic or semantic unit.

For a request covering a set of posts, inventory every requested post. Classify every candidate paragraph as intentional, accidental fragmentation, uncertain or outside scope. Every requested post must receive a final state: changed and verified, reviewed with no change and reason, or blocked with reason. Do not report complete coverage after inspecting a sample.

## Evidence and state

Use explicit states: inspected, baseline verified, candidate built, static validated, preview observed, authorized to apply, applied, readback verified, rendered verified, accepted, blocked, applied-but-unverified or rolled back. A successful save toast is not readback. A global CSS selector is not proof that every route or every post was visually inspected.

The final receipt states the target, baseline, change, coverage counts, tests, preview, write, readback, rendered routes, protected invariants, unresolved gaps and rollback state.

## Boundaries

A failed preview is an observation, not a diagnosis. A public page load does not prove administrative write access. The Blogger API v3 documents content resources such as posts, pages and comments; do not present it as a theme XML editor. If the browser is unavailable, produce a precise manual handoff rather than claiming deployment.

The module is a reusable method and a read-only local audit helper. It is not a hosted service, account connector, authenticated browser, universal XML compiler, compatibility certification or automatic synchronization system.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
