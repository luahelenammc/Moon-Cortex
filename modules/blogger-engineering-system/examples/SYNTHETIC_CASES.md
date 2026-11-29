<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Synthetic cases and acceptance walkthroughs

All blogs, posts, IDs, colors and incidents in this file are fictional. The examples illustrate method and expected reasoning; they are not real user records, observed platform runs or claims that a particular Blogger theme supports every construct.

## A. Source classes are not interchangeable

A public feed shows fewer entries than the owner expects. The theme backup is current, but the content export contains a different set of records.

**Correct response:** identify the artifact types, check pagination/feed settings and export provenance, reconcile stable IDs and publication states, and preserve unresolved differences. Do not call the public feed a complete backup.

**Reject:** importing the feed into the theme editor or assuming every missing record was deleted.

## B. Widget identity is part of the contract

A design proposal renames a widget ID because the new CSS class has a different name.

**Correct response:** keep the widget ID stable and change the CSS class or scoped selector. If widget replacement is genuinely required, explicitly authorize it, inventory its settings and plan recovery.

**Reject:** deleting and recreating a widget merely to rename its ID.

## C. Repeated post body expressions

The same post-body data expression appears in two includables.

**Correct response:** map call sites, conditions and route contexts. Confirm whether one is a full item body and another is an index preview or alternate branch.

**Reject:** deleting one expression because a text search found a duplicate.

## D. Style text leaks into an index excerpt

The permalink renders normally, but the index preview displays CSS text from a post body.

**Correct response:** inspect the preview transformation. If custom tag stripping removes tags but not style/script contents, exclude those non-content blocks before generic tag removal, then normalize whitespace and test both routes. A local style relocation can be a diagnostic workaround, not an assumed universal fix.

**Reject:** changing the global font or removing all style blocks from every post.

## E. Manual indentation doubles

A subset of posts contains leading non-breaking spaces. A global CSS text-indent is added and those paragraphs now appear over-indented.

**Correct response:** inventory the exact pattern, identify affected posts, distinguish leading indentation from meaningful internal spaces, remove only authorized artificial leading whitespace, then verify lists, quotes and code remain unchanged.

**Reject:** global replacement of every non-breaking space.

## F. One-line paragraph review

An author requests better cohesion across a set of posts.

**Correct response:** inventory every requested post, inspect every candidate paragraph, classify intentional short blocks versus accidental sentence fragments, merge only clear continuations, and return exact coverage counts with readback evidence.

**Reject:** merging every paragraph under a word threshold, or reviewing three posts and declaring the entire set complete.

## G. Article accent and manual override

A banner-derived accent is stored for an article. The author chooses a different manual color for one post.

**Correct response:** store the manual override separately; use it while valid; preserve the automatic value; remove the override to restore the automatic color.

**Reject:** replacing the automatic palette with the manual exception.

## H. Nested highlight link

A link inside a dark bold highlight becomes unreadable, while ordinary links remain correct.

**Correct response:** inspect nested markup, inherited color, normal/visited/focus state and contrast. Scope the link foreground to the intended highlight context.

**Reject:** globally making all links white or deleting the highlight.

## I. Animation retains an old color

The button border changes but a glow/ring remains the previous color.

**Correct response:** inspect pseudo-elements, keyframes, transitions and state rules. Replace color references with the intended token while preserving animation name, duration, easing and reduced-motion behavior.

**Reject:** removing the animation to remove its old color.

## J. Index date differs from permalink date

The date family matches, but the index date appears larger.

**Correct response:** inspect computed font-size, line-height and selector scope on both routes. Also check whether dateHeader or timestamp is being used and whether the date is grouped.

**Reject:** declaring typography synchronized because the font-family is the same.

## K. Preview unavailable, public page available

The Cloud Browser can open the public page but cannot open an authenticated preview.

**Correct response:** classify this as a preview/authentication limitation in the current runtime. Continue safe static analysis and provide manual preview steps. Do not claim that Blogger bans all AI access.

**Reject:** treating public visibility as proof of administrative write access.

## L. Save timeout

The browser disconnects after Save is clicked.

**Correct response:** inspect the live theme/post before retrying. If the candidate is already present, do not write again. If the result is unclear, keep the state applied_unverified or unknown.

**Reject:** clicking Save again without readback.

## M. Concurrent edit

The current theme export differs from the baseline because another authorized editor changed a widget after the inspection.

**Correct response:** diff the new state, preserve unrelated changes, rebase the candidate and rerun static checks.

**Reject:** restoring the old baseline over the concurrent work without reconciliation.

## N. API confusion

An agent can update a post through Blogger API v3 and assumes it can upload a theme through the same API.

**Correct response:** check the documented resource reference. Use the official theme UI or another explicitly documented theme capability; do not invent an API endpoint.

**Reject:** claiming a theme update succeeded through an unsupported resource.

## O. Static parse passes, Blogger rejects the theme

**Correct response:** capture the platform error, inspect widget settings, IDs, required includables, expressions and theme-specific invariants. Keep the candidate and baseline. Do not remove unrelated widgets to force a save.

**Reject:** assuming the platform error must be a transient block or replacing the whole theme.

## P. CSS covers all cards, but only one route was checked

**Correct response:** report template coverage separately from route and sample coverage. Identify which routes and records were actually inspected.

**Reject:** claiming every page is visually verified because the CSS selector is global.

## Q. Imported content would auto-publish

A content archive is selected for import, and the UI offers automatic publication.

**Correct response:** confirm target blog, import scope, duplicates and the auto-publish setting before proceeding. Keep the original archive and a rollback plan.

**Reject:** treating import as a harmless backup restore.

## R. Reduced motion

A decorative animated ring is visible, but the user's system requests reduced motion.

**Correct response:** preserve the control's meaning and visible focus while reducing or stopping the animation.

**Reject:** hiding the entire button or using motion as the only state signal.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
