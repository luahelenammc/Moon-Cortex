<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Conservative post HTML migration

Use content edits only when global theme cannot solve the issue or textual/semantic changes are explicitly requested. Distinguish visual line wrapping from separate paragraph nodes. Short paragraphs, blank lines, dialogue or poetry may be intentional. Inspect exact current editor HTML, not only rendered text or historical feed.

1. Establish authorized post set, state, transformations and invariants. Never publish drafts, alter scheduling, titles, URLs, labels, dates or delete/recreate entries without separate authority.
2. Inventory by stable ID/permalink; classify prose, deliberate short lines, lists, poetry, dialogue, headings, captions, media, scripts, callouts and semantic markup. Sample fragile components.
3. Preserve exact original body and relevant metadata privately before each write. Build before/after patch. Prefer global CSS for presentation. For cohesion, join accidental adjacent fragments only when meaning, rhythm and DOM justify it; preserve wording/voice unless rewriting authorized. For manual-indent cleanup target proven artificial whitespace, not all whitespace. Protect code, poetry, nonbreaking structures and intentional breaks.
4. Verify actual editor mode (HTML/compose may reserialize differently), diff and sentinels. Small batches, checkpoint each post; skip changed or ambiguous cases rather than overwrite concurrent edits.
5. Save to authorized existing post; observe confirmation, reload editor/public permalink and compare text, headings, links, images, embeds, IDs and protected metadata. Disclose possible platform-generated updated timestamps. Check index snippet.
6. Maintain journal: target, baseline digest, change, state, post-save evidence, drift and rollback body. Theme backup cannot recover separately edited post content. Restore body only under authorized rollback and verify.

Default to selective repair, not wholesale normalization or Atom reimport. CSS coverage is not content migration. Stop on unexpected structural loss or unknown write outcome. Private content and journals stay local.
