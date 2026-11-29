<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Blogger Engineering System

**Conceive, create, preserve and modernize a Blogger / Blogspot publication with AI.** The module now has two connected dimensions: decide what the blog should make possible, then engineer the site that can hold it. For creation, it searches for an existing suitable Blogger theme and adapts that lawful, technically viable donor before proposing a build from zero. For maintenance, it preserves the existing archive, template language, editorial conventions and owner-controlled administrative surface.

**[Start with Blogger Director](BLOGGER_DIRECTOR.md#first-use)** · [Complete module ZIP](../../downloads/blogger-engineering-system.zip) · [Agent Skill ZIP](../../downloads/skills/moon-blogger-engineering.zip)

- **Version:** 0.3.0-pre.1
- **Status:** public pre-release; two-dimensional conception and engineering method, synthetic decision corpus and read-only local audit
- **Canonical entry:** [Blogger Director](BLOGGER_DIRECTOR.md)
- **Transport surface:** [Complete module ZIP](../../downloads/blogger-engineering-system.zip)
- **Documentation:** CC BY 4.0; reference code: Apache 2.0
- **Scope:** publication purpose and editorial shape; Blogger theme discovery, provenance and license review; XML, Blogger template tags, CSS, JavaScript, post HTML, archive protection, authorized browser execution and post-change verification.

## Choose the route

| Starting point | Start here | What the work should produce |
|---|---|---|
| “I want a blog” but its purpose or audience relation is unclear | [Blog purpose and conception](docs/BLOG_PURPOSE_AND_CONCEPT.md) | A revisable concept brief, boundaries and open questions |
| Purpose is clear; find a design that already exists | [Template discovery and adaptation](docs/TEMPLATE_DISCOVERY_AND_ADAPTATION.md) | Search log, rights/technical assessment, shortlist and reversible adaptation plan |
| See how concept and template choices interact | [Synthetic creation cases](examples/SYNTHETIC_CREATION_CASES.md) | Worked decision paths; no real user data or compatibility claims |
| New blog, purpose and design already chosen | [Blogger Director](BLOGGER_DIRECTOR.md#first-use) | Safe, authorized implementation path |

| What needs attention | Start here | What the work should produce |
|---|---|---|
| Identify what is actually backed up, current or editable | [Source model and archive](docs/ARCHIVE_AND_IDENTITY.md) | Inventory, provenance, baseline and recovery plan |
| Repair a Blogger template | [Theme engineering](docs/THEME_ENGINEERING.md) | Structural map, minimal patch, XML checks and regression list |
| Diagnose why CSS looks different on the index and a post | [CSS cascade and rendered DOM](docs/CSS_CASCADE_AND_RENDERED_DOM.md) | Computed-style diagnosis and scoped correction |
| Keep home, archive and permalink views coherent | [Index and permalink parity](docs/INDEX_PERMALINK_PARITY.md) | Page-branch map and parity matrix |
| Improve reading comfort and visual hierarchy | [Editorial design](docs/EDITORIAL_DESIGN.md) | Typography roles, responsive rules and design tokens |
| Repair post HTML or editorial structure | [Content migration](docs/CONTENT_MIGRATION.md) | Per-post classification, reversible body patch and readback |
| Coordinate colors, nested links and animation | [Color and motion](docs/INTERACTION_COLOR_AND_MOTION.md) | Token map and state-preserving interaction patch |
| Work through a real browser | [Browser execution](docs/BROWSER_EXECUTION.md) | Authorized action or manual handoff |
| Protect and restore a publication | [Backup and rollback](docs/BACKUP_RESTORE_AND_ROLLBACK.md) | Separate theme/content backups and recovery evidence |
| Decide whether a result is genuinely complete | [QA and regression](docs/QA_AND_REGRESSION.md) | Coverage ledger, tests, observed results and unresolved gaps |
| Understand failures without inventing their cause | [Failure and recovery](docs/FAILURE_MODES_AND_RECOVERY.md) | Failure classification and next safe action |
| Define a bounded production change | [Change-set contract](docs/CHANGE_SET_SCHEMA.md) | Machine-readable scope, authorization, invariants and rollback |
| Protect owner data and review third-party code | [Security and provenance](docs/SECURITY_PRIVACY_AND_PROVENANCE.md) | Data-minimization and least-privilege controls |
| Assess template and product drift | [Compatibility and limits](docs/COMPATIBILITY_AND_LIMITS.md) | Explicit compatibility scope and claim ceiling |

The [synthetic casebook](examples/SYNTHETIC_CASES.md) demonstrates the method. The [offline audit helper](reference/README.md) inspects local XML without connecting to or changing Blogger. The [technical references](docs/REFERENCES.md) identify the official product and standards sources.

## What makes this different

Blogger's theme XML, content export, individual post HTML and rendered browser page are different artifacts. A content backup is not a theme backup; an Atom feed is not a complete live-state guarantee; a valid XML document is not proof that Blogger accepts it; a successful save is not proof that all page types still render correctly. This module makes those distinctions operational.

It also treats legacy content as an asset. Existing widgets, Blogger data expressions, credits, article markup, image behavior, authorial line breaks and established design conventions are not disposable merely because a new theme could replace them.

## Distribution and authority

The repository is the canonical public method. Give an AI the [Blogger Director URL](BLOGGER_DIRECTOR.md#first-use) first and ask it to load only the references relevant to the task. Use the complete ZIP when live retrieval is unavailable, incomplete or offline. The Agent Skill is a procedural projection, not an installation of browser access or account permissions.

No file in this module contains a real blog identifier, post body, backup, cookie, credential, private screenshot or personal theme export. Examples are synthetic. The module does not promise universal compatibility, automatic deployment, a Blogger connector or an authenticated Cloud Browser.

**Google's Blogger documentation remains authoritative for the current product UI and supported template features.** This module explains how to reason about them safely; it does not replace the platform documentation or its licensing and access rules.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
