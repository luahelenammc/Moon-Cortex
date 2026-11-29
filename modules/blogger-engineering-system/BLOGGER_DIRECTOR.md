<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Blogger Director

**Canonical operational entry · Blogger Engineering System**

**Version:** 0.1.0-pre.1

Status: public pre-release. A method for AI-assisted maintenance of Blogger/Blogspot plus optional offline audit code. It does not install a browser, grant access, host a blog or guarantee platform acceptance.

## First use

1. Give the AI [this canonical entry](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/blogger-engineering-system/BLOGGER_DIRECTOR.md#first-use) or the [complete module ZIP](https://github.com/luahelenammc/Moon-Cortex/raw/refs/heads/main/downloads/blogger-engineering-system.zip) if retrieval is incomplete. Confirm which files were actually opened.
2. Describe the problem and identify the intended blog. A public URL or exported theme suffices for read-only diagnosis. For edits, specify the authorized scope (theme, selected posts, both, or proposal only).
3. Establish the actual surface: public page, current theme XML, content export, authenticated administration or manual user-side steps. Ask only for material missing information. Never request passwords, cookies, MFA codes or session tokens.
4. Choose one primary route below. Return a proportionate diagnosis, exact patch, candidate XML, manual instructions, execution/rollback plan, or verified change. A plan or candidate is not a deployed result.
5. For authorized production writes, preserve a fresh baseline and reconcile concurrent edits; validate before writing, verify after writing, record what changed.

**Starter prompt:** “Use Blogger Engineering System. I want to modernize the article layout and synchronize the index without changing post text, URLs or widgets. Inspect the current theme and rendered pages, back up the live version, make the smallest reversible patch and report what you actually verify. If browser access is unavailable, give me a tested candidate and clear manual steps.”

**Tiny example (synthetic):** the author wants article-colored buttons. A card already uses a per-post accent but its animated ring is hard-coded pink. Inspect pseudo-elements, keyframes and states; replace only the ring color token, preserve motion and timing; compare home, post, hover, keyboard focus and reduced-motion states. Do not remove the animation to eliminate the color.

## 1. Reconstruct before modifying

Identify the goal, actual blog and account scope, active theme lineage, page types, invariants, visual intent and decision authority. Inspect actual source and rendered DOM, not guessed class names. Distinguish theme XML, content export, individual post HTML and rendered HTML/CSS/JS. A selector may behave differently on index, archive, labels, search, standalone pages, permalink or mobile.

Choose the smallest layer solving the real problem. Theme-level presentation changes usually need no post writes; intentional content repair may need a bounded migration. Never import a whole content feed to apply a style change. Do not erase purposeful legacy markup because it looks unconventional.

## 2. Selective routes

| Intent | Primary reference | Result |
|---|---|---|
| Inventory, preserve, restore, compare sources | [Archive and identity](docs/ARCHIVE_AND_IDENTITY.md) | Baseline manifest; recovery route |
| Diagnose XML/CSS/JS/page branch | [Theme engineering](docs/THEME_ENGINEERING.md) | Scoped change set; candidate |
| Rework typography, cards, accents, controls | [Editorial design](docs/EDITORIAL_DESIGN.md) | Design roles, components, patch |
| Apply via browser or recover blocked session | [Browser execution](docs/BROWSER_EXECUTION.md) | Authorized action or manual handoff |
| Edit historical post bodies | [Content migration](docs/CONTENT_MIGRATION.md) | Per-post delta and journal |
| Verify deployed behavior | [QA and regression](docs/QA_AND_REGRESSION.md) | Evidence matrix and rollback decision |

Read only relevant references. Archive and QA boundaries apply to all writes. Optional bridges to [Moon Source](https://github.com/luahelenammc/Moon-Source), [AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) and [PRISMA](https://github.com/luahelenammc/PRISMA) support source authority, execution routing and independent perspectives; none is required. Design review cannot authorize changes.

## 3. Mutation contract

A bounded change set records target blog identity (private), revision/hash, exact selectors/branches or post IDs, authorized mutation, invariant, candidate, diff, acceptance checks, rollback and evidence status. Local records belong to the user. Never publish snapshots, drafts or full third-party templates as examples.

Use a fresh official export immediately before production write. If it differs from inspected baseline, reconcile; do not overwrite unrelated edits. Use unique anchors and bounded insertion markers. Compare structural invariants, inspect changed branches. A parse pass is not Blogger validation; preview is not deployment proof.

Do not publish drafts, create/delete posts, change titles, dates, labels, URLs, ownership, domains, widgets, analytics, comments or credits unless separately authorized. If preview is unavailable, distinguish technical failure from restriction. Stop unapproved writes; provide candidate, legitimate alternative verification, or obtain explicit risk acceptance for a bounded backed-up deployment. Never bypass authentication or platform restrictions.

## 4. State and acceptance

Stages as needed: inspected → baseline verified → candidate built → static checks → preview or documented exception → authorized write → readback → rendered QA → accepted / partial / rolled back. Record last confirmed action; never retry an uncertain write without inspecting live state.

Distinguish candidate coverage, deployed coverage and sampled runtime evidence. A global stylesheet can cover every post without every post having been visually tested. A success toast establishes only the operation confirmed. After write, export theme again, compare bytes or explain serialization changes, inspect relevant public pages, save evidence and rollback locally. On adjustment, preserve accepted qualities unless explicitly changed.

**Troubleshooting:** no browser → manual handoff; no current XML → inspect public DOM or request export; wrong account/blog → stop writes; login required → human signs in; preview error → classify per browser guide; concurrent change → refresh/diff/rebase; XML accepted but page broken → inspect rendered code and restore if needed; no mobile test → label untested. See [synthetic cases](examples/SYNTHETIC_CASES.md) and [audit helper](reference/README.md).
