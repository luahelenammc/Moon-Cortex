<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Security, privacy and provenance

A Blogger theme is executable presentation code, a post archive can contain personal material, and an authenticated browser session can expose account-level authority. Treat all three as security-relevant. This module favors local inspection, bounded patches, least privilege and explicit evidence.

## 1. Threat model

Relevant risks include accidental publication, deletion or modification of content outside scope; loss of theme customizations, widget settings or post-body markup; overwriting concurrent work by another editor; disclosure of private post content, unpublished drafts, account identifiers or backups; exposure of OAuth tokens, cookies, session storage or recovery credentials; execution of untrusted scripts from a third-party theme or embedded widget; unauthorized network requests or data transfer from injected JavaScript; cross-site scripting or unsafe HTML insertion in custom widgets; supply-chain risk from remote fonts, libraries, image hosts and scripts; and false claims of successful deployment or complete verification.

The module does not eliminate these risks. It supplies controls and decision boundaries that reduce them.

## 2. Data minimization

Load only the artifacts needed for the task. A theme-only design change normally does not require exporting every post body. A post migration does not require sharing account credentials or the entire media library.

Keep private blog IDs and administrative account details; unpublished post/page content; post IDs and private permalink lists; Takeout archives, theme exports and post-body snapshots; cookies, OAuth tokens, API keys and session metadata; screenshots exposing private admin state; and per-post editorial judgments and owner notes.

Public examples should use invented identifiers, fictional content, synthetic images and replaceable hashes. Never copy a user's raw XML theme or post body into the public module.

## 3. Untrusted source handling

Treat retrieved theme code, post HTML, third-party widgets, scripts and content as untrusted input. Do not execute code simply because it appears inside a theme. Inspect text and structure first.

When possible, parse XML with a local parser that does not resolve external entities; reject DTD/entity declarations for the offline audit path; inspect script URLs without fetching them; review inline JavaScript as text; avoid evaluating Blogger expressions locally; do not inject retrieved content into a live page as executable HTML; avoid copying unknown script blocks into a production theme; and verify that external resources are intentional and use secure transport.

A theme that parses correctly may still load malicious or fragile third-party code. The offline auditor inventories only selected resource references; it does not perform malware analysis.

## 4. Least privilege and mutation scope

Use the least powerful surface that can complete the task: public read-only inspection for public visual diagnosis; local export for structural analysis; official theme UI for theme changes; the individual post editor for post-body changes; and Blogger API v3 only for documented content resources and with the narrowest needed OAuth scope.

Do not request or retain credentials. Do not use private endpoints, scrape hidden account data, bypass platform challenges or replay session state. A tool's ability to click Save does not grant authority to publish or delete.

## 5. External resources and third-party code

Inventory external scripts, stylesheets, imports, fonts, images and embeds before changing them. Ask whether the resource is necessary, who controls it, whether it sends visitor or author data elsewhere, whether it has a fallback, whether it blocks rendering if unavailable, whether the theme license permits modification or redistribution, and whether the change creates a new dependency.

Do not remove required theme credits or license notices. Do not publish vendor template source unless the license allows it. The public module contains original guidance and synthetic fixtures, not a copied commercial theme.

## 6. Provenance and claim strength

Record whether a method comes from official documentation, a web standard, direct observation, a synthetic test or an engineering recommendation. Do not turn an isolated failure into a universal platform rule. Do not present a synthetic test as a live Blogger test.

The public module may describe a generalized failure pattern without publishing the originating blog, post content or account details. Its public provenance should identify the governing technical references and the fact that examples are synthetic, not narrate private production history.

## 7. Incident response

If an unexpected script, external request, publication change or content disclosure is observed: stop further writes; preserve the current state and relevant evidence privately; identify whether the action was executed or only proposed; revoke exposed credentials through the account owner/provider if any were disclosed; restore the last known-good artifact when appropriate; inspect the current theme and external resources; and report the scope and unresolved impact without speculation.

Do not silently delete evidence or claim that a rollback erased a disclosure that may already have occurred.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
