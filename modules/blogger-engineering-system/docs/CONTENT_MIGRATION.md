<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Content migration: post HTML and editorial structure

Post-body changes are higher risk than theme-level presentation because they touch authored material, may affect publication metadata and can be difficult to reconstruct from a theme backup. Prefer a global theme solution when it genuinely solves the problem. Migrate content only when the body itself needs correction or the theme cannot safely express the desired behavior.

## 1. Distinguish visual wrapping from document structure

A paragraph that occupies one line in a screenshot may be a normal paragraph that simply fits the viewport. A paragraph that appears as a single line in the HTML is a separate DOM block. A hard line break inside one paragraph is different again. Inspect raw editor HTML and rendered DOM before deciding what to change.

Potential sources of fragmentation include adjacent p elements that split a single sentence or syntactic unit; repeated empty p or br elements used as vertical spacing; pasted text with each source line wrapped in a separate paragraph; non-breaking spaces used as manual indentation; headings or quotations incorrectly encoded as ordinary paragraphs; and deliberate short paragraphs whose visual isolation is part of the writing.

Do not use paragraph count, word count or screen line count as a standalone editorial quality measure.

## 2. Classification before editing

For every requested post, inspect the full body and classify candidate blocks:
- **KEEP:** intentional short paragraph, quote, heading, list item, caption, poem, dialogue or rhetorical beat;
- **MERGE:** adjacent paragraph nodes form one clear sentence or continuous syntactic unit and the split appears accidental;
- **REMOVE_SPACING_ONLY:** empty or whitespace-only block has no semantic role and is demonstrably being used as layout spacing;
- **NORMALIZE_INDENT:** artificial leading spaces or non-breaking-space indentation duplicate a global CSS treatment;
- **REVIEW:** ambiguous, potentially intentional or context-dependent;
- **OUT_OF_SCOPE:** not authorized for the current task.

A request for cohesion does not authorize stylistic rewriting. Keep the original wording and order unless rewriting is explicitly requested. If the author requests prose revision as well as HTML repair, record those as separate transformation classes.

## 3. Paragraph cohesion decision rule

A merge is justified when the following evidence converges:
1. the first block is grammatically incomplete or syntactically dependent on the next;
2. the second block continues the same sentence or clause;
3. punctuation and capitalization support continuity;
4. no rhetorical pause, speaker change, quotation boundary, heading or semantic shift is being erased;
5. the rendered reading improves without changing emphasis or meaning.

A merge is not justified merely because a paragraph contains fewer than a chosen number of words; occupies one line on desktop; is a short sentence; has extra vertical space; or violates a generic writing rule.

When uncertain, leave it unchanged and mark REVIEW. The correct goal is cohesion, not uniform paragraph length.

## 4. Manual indentation and non-breaking spaces

Some legacy posts use repeated non-breaking spaces or literal whitespace to imitate a first-line indent. If a global CSS text-indent is introduced, the old manual indent may create a double offset.

Before removing anything, inspect the exact character sequence and location; distinguish leading indentation from meaningful internal non-breaking spaces; exclude code, poetry, tables, quotations and preformatted content; inventory every post that contains the pattern; record the exact before-state and intended transformation; apply the smallest body patch; and confirm the CSS applies only to intended prose paragraphs.

Never replace every occurrence of &nbsp; across a blog. Non-breaking spaces can be meaningful inside names, numbers, abbreviations and typography.

## 5. Style and script blocks inside post bodies

A post may contain inline style or script elements for a legitimate embed or legacy presentation. If the index preview removes tags without removing the contents of style/script elements, raw CSS or JavaScript can appear as excerpt text.

First determine whether the style/script block is part of the post body, a theme resource or an embedded third-party component. Then choose the smallest safe route: repair the preview/excerpt transformation in the theme; move a local style block only when its location is the actual cause and the move preserves scope; extract repeated styling into the theme only when the content and owner authorize it; or leave a self-contained embed untouched if it is intentional and the preview can be safely isolated.

A local workaround that moves a style block to the end of a post can help confirm the diagnosis, but it should not be generalized without testing all routes and the affected post set. The more durable pattern is to exclude non-content blocks before generic tag stripping and then normalize the text excerpt.

## 6. Protected structures

Unless explicitly in scope, preserve title, URL/permalink, publication date, labels and status; post ID and page ID; author identity and attribution; image URLs, captions, alt text and order; embedded media and external links; heading hierarchy; lists and nested lists; quotations and citations; rating boxes, callouts and custom components; comments and comment affordances; inline scripts/styles required by a legitimate embed; deliberate line breaks, poetry, dialogue and whitespace-sensitive code.

A post-body repair should not be implemented by deleting and recreating the post. That risks changing its identity and metadata.

## 7. Batch procedure and coverage ledger

For a request covering multiple posts:
1. inventory the complete requested set by stable post ID/permalink;
2. verify that the set is complete, including pagination and any requested drafts/pages;
3. create a private per-post baseline digest;
4. classify every candidate paragraph and component;
5. prepare a per-post diff;
6. process a small batch and save;
7. reopen each edited post in the HTML editor;
8. compare body structure and protected metadata;
9. inspect the public permalink and index preview;
10. record changed, reviewed-no-change, skipped, blocked and verified counts.

The ledger must account for every requested post. If there are 25 requested posts, the final coverage total must reconcile to 25. A statement such as “the remaining posts looked fine” is insufficient unless the review actually covered the full requested set and every no-change result has a reason.

A successful edit to two posts does not establish completion for the other 23. Do not claim all posts were fixed from a sample.

## 8. Save and readback

The Compose editor and HTML editor may serialize markup differently. Use the HTML editor when the task concerns exact markup, and inspect the body after saving. A save toast alone is not proof that the intended HTML persisted.

After each post, reload the editor; verify transformed blocks and preserved structures; check the public permalink; check the corresponding index snippet; compare title, URL, date, labels and status; record platform-normalized markup; and preserve the before-body for authorized rollback.

Do not continue a batch after unexpected content loss, broken media or a changed permalink. Stop, inspect and restore the last known-good body if needed.

## 9. Post migration record

The public [post-migration schema](../schemas/post-migration.schema.json) describes a private record. It should include stable identity, baseline digest, classification counts, transformation list, protected invariants, save/readback state, route evidence and rollback. Do not publish actual post IDs, bodies or private editorial journals.

## 10. Acceptance

A post is accepted only when the change stayed within authorized scope; original wording is preserved unless rewriting was requested; every modified paragraph has a defensible cohesion reason; intentional short paragraphs and quotes remain intact; no media, links, headings, lists or custom embeds were lost; editor readback matches the intended transformation; permalink and index preview are correct; and rollback material exists.

See [Synthetic Cases](../examples/SYNTHETIC_CASES.md) and [QA](QA_AND_REGRESSION.md).


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
