<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Blogger Director

**Canonical operational entry · Blogger Engineering System**

**Version:** 0.3.0-pre.1 · **Status:** public pre-release

The Blogger Director governs two connected dimensions: **publication conception** (what the blog is for, what it should hold, and what relationship it wants with writers and readers) and **Blogger engineering** (how to find, assess, adapt, preserve and verify a working theme and site). For a new blog, begin with purpose when it is unresolved, then search for a suitable existing Blogger theme and adapt it. Do not default to building the theme from zero. For an existing blog, route directly to the smallest maintenance method that solves the request. This is not a universal theme, hosted service, browser connector or promise that an AI can administer every Blogger account.

## First use

1. Give the AI this [canonical entry](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/blogger-engineering-system/BLOGGER_DIRECTOR.md#first-use). If retrieval is incomplete or offline, give it the [complete module ZIP](https://github.com/luahelenammc/Moon-Cortex/raw/refs/heads/main/downloads/blogger-engineering-system.zip). Ask it to report which files it actually opened.
2. Say whether the task is to conceive/create a blog, redesign an existing publication, or maintain a current artifact. For creation, first clarify only the purpose and constraints that change design decisions; follow [Blog Purpose and Conception](docs/BLOG_PURPOSE_AND_CONCEPT.md), then [Template Discovery and Adaptation](docs/TEMPLATE_DISCOVERY_AND_ADAPTATION.md). For maintenance, state the intended outcome and identify the public blog or local artifact. For read-only diagnosis, a public URL or exported file may be sufficient. For mutation, identify the authorized blog, exact scope and permitted actions.
3. Establish which surfaces really exist in the current session: public page, local theme XML, Takeout content export, individual post HTML, authenticated Blogger administration, supported API, Cloud Browser or human-operated UI. Never assume that one surface's login or permissions carry over to another.
4. Choose the smallest route that can solve the problem. A typography problem usually belongs in the theme; a deliberate body-content repair belongs in a selected post; an index/permalink mismatch requires branch diagnosis; a failed preview requires failure classification, not an invented explanation.
5. Return the result at its actual evidence level: diagnosis, proposed patch, candidate XML, static validation, preview observation, authorized write, readback, rendered sample or accepted completion. Do not collapse these states.
6. For a production write, preserve a fresh baseline, check for concurrent changes, apply a bounded reversible patch, read back the saved source and inspect the affected public routes.

## Route map

| Task | Canonical reference |
|---|---|
| Decide what the publication is for | [Blog purpose and conception](docs/BLOG_PURPOSE_AND_CONCEPT.md) |
| Find and adapt a suitable existing theme for a new blog | [Template discovery and adaptation](docs/TEMPLATE_DISCOVERY_AND_ADAPTATION.md) |
| Review synthetic creation decisions | [Creation casebook](examples/SYNTHETIC_CREATION_CASES.md) |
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

Every production change set records private target identity, artifact type, baseline digest, exact scope, owner authorization, allowed and prohibited mutations, expected patch anchors, protected invariants, acceptance checks, rollback artifact and evidence state. New-blog concept and theme candidate records use the public schemas in `schemas/`; populated records, searches and account details remain private. Keep a third-party donor template immutable, record its provenance/license/credits, and adapt a separate copy only within the verified rights.

Do not change titles, dates, labels, permalinks, ownership, domain settings, publication status, comments, widgets, analytics, attribution or credits unless the request separately authorizes that dimension. Never import a content archive merely to style the theme. Never replace a theme wholesale when a local patch solves the problem.

## Editorial integrity

A short paragraph is not automatically a defect. It may be dialogue, poetry, a deliberate pause, a citation, a section transition or a sentence whose visual isolation is part of the author's voice. A line that wraps visually is not necessarily a separate paragraph in the HTML. Conversely, several adjacent DOM paragraphs may form one syntactic or semantic unit.

For a request covering a set of posts, inventory every requested post. Classify every candidate paragraph as intentional, accidental fragmentation, uncertain or outside scope. Every requested post must receive a final state: changed and verified, reviewed with no change and reason, or blocked with reason. Do not report complete coverage after inspecting a sample.

## Evidence and state

Use explicit states: inspected, baseline verified, candidate built, static validated, preview observed, authorized to apply, applied, readback verified, rendered verified, accepted, blocked, applied-but-unverified or rolled back. A successful save toast is not readback. A global CSS selector is not proof that every route or every post was visually inspected.

The final receipt states the target, baseline, change, coverage counts, tests, preview, write, readback, rendered routes, protected invariants, unresolved gaps and rollback state.

## Boundaries

A failed preview is an observation, not a diagnosis. A search result is a lead, not an endorsement or license grant. A free download does not establish modification rights. Begin with built-in Blogger themes or a verified third-party Blogger theme, and preserve attribution when required. A public page load does not prove administrative write access. The Blogger API v3 documents content resources such as posts, pages and comments; do not present it as a theme XML editor. If the browser is unavailable, produce a precise manual handoff rather than claiming deployment. Never tell a new-blog user to replace a live theme before preserving a fresh theme backup and testing a candidate in an authorized safe context.

The module is a reusable method and a read-only local audit helper. It is not a hosted service, account connector, authenticated browser, universal XML compiler, compatibility certification or automatic synchronization system.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
