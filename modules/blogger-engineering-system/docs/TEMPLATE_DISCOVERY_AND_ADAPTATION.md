<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Template Discovery and Adaptation

**Creation route · search for a suitable existing Blogger theme before proposing a new theme implementation**

The default creation strategy is discovery, selection and adaptation. The module should first look for Blogger themes that already embody the user's purpose and visual direction, then adapt a lawful, technically suitable candidate. “Build the entire theme from zero” is a last resort for a demonstrated need that existing themes cannot meet, not the automatic response to a new blog request.

This guide covers a new Blogger publication and a substantial redesign when the user wants a different template. It does not authorize importing a theme to a live blog. The user owns platform, account and publication decisions.

## Entry conditions and route order

Use the [Blog Purpose and Conception](BLOG_PURPOSE_AND_CONCEPT.md) route when the purpose or publication shape is materially undecided. If the user already knows what the blog is for, capture a compact working brief and continue without making them repeat it. For repair of an existing blog, follow the existing technical routes instead of beginning a redesign.

The creation sequence is:

1. Resolve the user's purpose, audience relation, content forms, privacy boundaries, maintenance capacity and sensory preferences, or mark unresolved items.
2. Translate those into search criteria and hard requirements.
3. Search existing Blogger themes, beginning with the platform's own theme choices when relevant, then public third-party sources and repositories.
4. Verify that each promising result is actually a Blogger theme and find the creator's authoritative download and current license terms.
5. Compare a small shortlist, keeping unknowns visible. Recommend one or more candidates with tradeoffs, not an unexplained winner.
6. Inspect the selected source offline, assess its structure and dependencies, and create a reversible adaptation plan.
7. Build and test a candidate on a safe route before any production change; preserve backups and explicit authorization for writes.

If no candidate passes the legal, technical and care gates, explain the mismatch. Search again with revised criteria, adapt an eligible donor theme with permission, use a built-in theme, or propose a narrowly scoped original implementation. Do not pretend the search proved that no suitable theme exists unless its scope is recorded.

## 1. Turn the concept brief into search criteria

Derive criteria from the user's actual intended experience, not from the most familiar theme genre. Capture:

- primary purpose and expected content forms;
- desired front door: latest posts, curated introduction, portfolio, archive, resource index or another structure;
- visual references and qualities in ordinary language (quiet, dense, archival, playful, editorial, image-led, restrained, experimental);
- required page behavior: labels/categories, search, pages, series navigation, comments, author attribution, image galleries or widgets;
- responsive and accessibility needs, including keyboard use, contrast, zoom, reduced motion and image descriptions;
- editing comfort: what should be configurable in Blogger's interface and what source-level changes the user can maintain;
- constraints: free or paid, commercial use, attribution tolerance, language, performance, privacy, custom domain and support needs;
- what must not be imported: unwanted ads, trackers, subscription gates, scripts, external fonts, sample content or third-party branding.

Separate hard gates from preferences. A hard gate can disqualify a theme (not actually Blogger XML, incompatible license, missing required feature, unacceptable active dependency). A preference helps rank eligible choices (color, card shape, typography). Do not use a visual match to waive a license or security concern.

## 2. Search in a traceable, low-risk way

Search the web using combinations of platform + content form + layout + visual quality + constraint. For example:

- `Blogger XML theme editorial long-form minimal`
- `Blogger template portfolio photography grid XML`
- `Blogger theme documentation accessibility no jQuery`
- `Blogger XML template archive magazine labels`
- `site:github.com Blogger template XML license`

These are query patterns, not endorsements or proof of availability. Search current web results, creator sites, public code hosts and the Blogger theme/customization surface relevant to the user's account. Open the creator's own demo, release page, documentation and license rather than relying on copied descriptions or re-upload aggregators.

At runtime, use an actually available general web-search or browser capability to gather current candidates; the module itself does not provide that tool. If search is unavailable, give the user the tailored queries and criteria, ask them to share candidate links or files, and keep the state `search pending`. Never claim to have searched when you only drafted queries.

Keep a discovery log with query, date, source URL, exact template name/version, official creator/download URL, demo URL, license URL and reason considered. Search result rank, “free” wording, a live demo or a filename ending in `.xml` proves neither authorization nor safety.

### Source and rights gate

Before retaining a candidate, identify who created it and verify current terms for:

- permission to download and use the theme;
- modification rights and whether a modified theme may be used on the intended blog;
- personal versus commercial restrictions;
- required footer credits, attribution or links;
- number of installations, redistribution and sublicensing restrictions;
- separate licenses for fonts, icons, images, scripts and other bundled assets;
- update, support and paid-feature differences, if relevant.

Keep attribution and embedded credits unless the exact applicable license clearly permits removal. Do not strip affiliate, author or license links as a “cleanup.” Do not redistribute a modified template or put it in a public package unless the rights allow that. An unclear license is a blocker for adaptation, not an invitation to infer permission from free access. If terms conflict or the intended use is high-stakes, ask the owner to resolve it or choose another candidate; this module is not a legal opinion.

## 3. Confirm technical fit before visual ranking

A candidate must be a theme intended for Blogger's template system, not merely a static HTML page, WordPress theme, screenshot, CSS kit or export from another platform. File extensions alone are insufficient.

Inspect the actual source without executing it. Record:

- XML well-formedness and namespaces;
- Blogger sections, widgets, IDs, includables, includes, data expressions and conditionals;
- intended page branches and how the theme handles index, post, archive, label, search and static pages;
- CSS organization, responsive breakpoints, design tokens and state behavior;
- JavaScript inventory, event hooks, obfuscation, inline scripts and external requests;
- remote fonts, images, libraries, analytics, CDNs, trackers, forms and other dependencies;
- post-body assumptions, image ratios, comments, navigation, search, feeds and widget settings;
- maintenance signals: author identity, source readability, documentation, change history and known Blogger generation assumptions.

Do not run a downloaded script or open an unknown demo in a logged-in administrative session. Use ordinary public viewing only when appropriate; isolate downloads and static inspection. Obfuscated code, unexpected remote calls, credential requests, unexplained redirects or unknown binary downloads are disqualifying until independently understood.

Use the local [XML audit helper](../reference/README.md) for structural indicators. Its report does not certify Blogger compatibility, license compliance, script safety or visual quality.

## 4. Compare candidates without false precision

Apply hard gates first. Then compare eligible candidates against the user's criteria. A simple 1–5 fit scale can help if the user finds it useful; unknown evidence remains `unknown`, not a zero or a favorable assumption.

| Dimension | Questions |
|---|---|
| Purpose fit | Does its front door make the intended work legible? |
| Editorial fit | Are long/short, visual/reference or episodic posts supported without awkward workarounds? |
| Navigation | Can visitors find the archive, topic, series or project path they need? |
| Visual fit | Which desired qualities already exist, and which are adaptable without replacing the whole theme? |
| Blogger fit | Does the file use Blogger structures and behavior that match the intended platform? |
| Accessibility and mobile | Are reading, navigation, focus, contrast, zoom and responsive behavior credible and testable? |
| Maintenance | Can the user understand and keep the necessary changes? |
| Rights and provenance | Are source, license, attribution and asset terms clear for this use? |
| Technical risk | What scripts, remote services, trackers, old dependencies or unsupported assumptions remain? |

Present a shortlist with the evidence source, strengths, mismatches, unknowns, license, dependencies and expected adaptation effort. A recommendation should identify the tradeoff it accepts. The user may choose a less “complete” theme whose visual or editorial character fits better.

## 5. Adapt the selected theme as a donor, not as a blank canvas

Keep the downloaded source immutable and separately identified. Record source URL, creator, version, retrieval date, file hash, license, required attribution and bundled dependencies. Make a copy for adaptation; do not silently overwrite the source or imply authorship of the donor work.

Create a mapping before editing:

| User need | Existing theme element | Keep / adapt / omit | Reason and rights check |
|---|---|---|---|
| [need] | [widget, section, token or page branch] | [decision] | [evidence] |

Prefer the smallest adaptation that aligns the theme with the concept brief: typography and color tokens, spacing, post-card hierarchy, labels, archive navigation, title treatment, image behavior and specific Blogger widget settings. Preserve functional Blogger expressions, widget identity, author credits and useful authorial choices. Replace a whole section only when its role is unnecessary or structurally incompatible and the license permits the adaptation.

Do not import demo posts, remote assets or scripts merely because they appear in a demo. Recreate a desired function with native Blogger controls or simpler local CSS when that satisfies the need and keeps behavior maintainable. If a request requires copying code or assets from a second donor, assess that source and its license separately.

## 6. Build a reversible candidate

The candidate package should keep separate:

- untouched original donor file and provenance record;
- user's concept brief and requirements;
- adaptation map and patch/diff;
- candidate XML;
- license/attribution notes;
- static audit and known gaps;
- manual installation and rollback instructions.

For an existing live blog, follow [Archive and Identity](ARCHIVE_AND_IDENTITY.md) and [Backup and Rollback](BACKUP_RESTORE_AND_ROLLBACK.md) before mutation. Blogger's official instructions distinguish content backup from theme backup; download the current theme immediately before a theme replacement. For a new blog, if the user wants a safe import test, ask them to create or designate a test blog using their own account. Do not assume the current session can create one or that a live blog is a staging environment.

The Blogger interface supports choosing and customizing its available themes; the official help also documents editing HTML/CSS and downloading a theme backup. Current labels and routes can change, so consult [official Blogger theme help](https://support.google.com/blogger/answer/1227173?hl=en) and [design customization help](https://support.google.com/blogger/answer/176245?hl=en) at execution time.

## 7. Validate, install and learn from the result

Use progressive evidence:

1. **Rights review:** intended use and attribution are supported by the exact license and asset terms.
2. **Static inspection:** parse XML; inspect namespaces, required Blogger structures, duplicate IDs, unresolved includes and unexpected dependencies. Preserve audit output.
3. **Candidate review:** compare the patch against the donor, check protected behavior, links, labels, expressions and credit. Inspect scripts as text; do not execute untrusted code.
4. **Safe import test:** with the user's authorization, import on the designated test blog or use an official preview path that is actually available. A local parser cannot replace Blogger's own acceptance.
5. **Rendered checks:** inspect representative index, archive, label/search, post and static-page routes; desktop/mobile, keyboard/focus, zoom, image and reduced-motion behavior as relevant.
6. **Production:** only after separate authorization, fresh backup, concurrency check, bounded write and readback. Record applied, rendered and unverified states separately.
7. **Handoff:** document how to change normal settings in Blogger, which XML edits are custom, where credits must remain, how to restore the backup, and which dependencies need future review.

A successful theme import is not proof of license compliance, security, accessibility, performance or complete route coverage. If an observed result fails, classify it using [Failure Modes and Recovery](FAILURE_MODES_AND_RECOVERY.md); do not keep patching blindly.

## Candidate decision record

The public schema at [`schemas/template-assessment.schema.json`](../schemas/template-assessment.schema.json) defines a shareable structure for a private decision record. Do not publish user search history, account URLs, downloaded third-party source or private contact details by default. Keep exact candidate URLs and license evidence in the user's local record; synthetic examples belong in public fixtures.

## When starting from zero is justified

Consider a small original theme or component only after discovery shows that available, lawful Blogger themes cannot satisfy a hard requirement, or the user explicitly wants a bespoke implementation after understanding cost and maintenance. Define the smallest missing capability, prove that adapting an existing donor is unsuitable, and reuse Blogger's documented structure and user-available components. “No template looks exactly right” is not enough: the normal route is to find the closest lawful donor and adapt its design layer.

## Limits

Search results age. Third-party licenses and downloads change. Static review can find indicators but cannot guarantee that a theme is safe. Blogger can change template behavior. A theme is not an account, domain, content archive or publishing strategy. No step here creates an account, obtains credentials, grants browser permissions, installs a theme or publishes content without an authorized user action.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
