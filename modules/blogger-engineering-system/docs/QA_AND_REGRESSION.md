<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# QA and regression contract

Evidence states: not run, blocked, static pass, preview observed, applied, readback verified, rendered sample verified, accepted, rolled back. Record timestamp, route, viewport, digest and checks. Do not claim complete visual coverage from samples.

| Gate | Minimum evidence |
|---|---|
| Identity/mandate | Correct blog, scope and actual access |
| Archive | Fresh snapshot/hash, inventory, rollback |
| Candidate | XML parse; bounded diff; protected widget IDs/expressions/credits; CSS/JS checks or explicit limits |
| Preview | Actual render or documented unavailable state + explicit deployment exception |
| Apply | Exact UI confirmation or independently established live change |
| Readback | Fresh export vs candidate, explain normalization |
| Runtime | Relevant routes, loaded fonts, computed values, contrast, console, interactions |
| Final state | Coverage vs sample evidence; gaps and rollback |

## Regression matrix

- Route parity: permalink, index, archive/label/search, static page, mobile-specific templates. Check title/date/preview font and size; document intentional differences.
- Legacy: prose, deliberate one-line paragraphs, b/strong, nested/visited links, callouts, ratings, notes, tables, gallery/lightbox, captions, anchors, widgets, credits. Keep sentinel IDs privately.
- Layout: narrow/medium/wide viewports (e.g. 320, 390, 768, 1024, 1440 CSS px if available), reflow, zoom, overflow, touch, focus, keyboard, font fallback and loading. These are suggested checks, not compliance certification.
- Accent: manual wins, removing restores auto, invalid/missing fallback, correct identity across routes and dynamic cards, highlight-link contrast, independent page-navigation token. No stale hard-coded colors in animated layers.
- Motion: preserve animation, duration, easing, hover/focus/active; reduced-motion behavior. Check computed state and visible output.
- Content: no unapproved change to body/ID/permalink/title/date/labels/status. Preserve media, embeds, comment affordances. For migration compare exact body/metadata per post.
- Safety: no unauthorized publication, credential capture, private source leakage, destructive bulk import or unreviewed external scripts/data transfers.

The [audit helper](../reference/README.md) hashes and inspects XML and compares selected structural invariants. It does not validate Blogger semantics, CSS/JS, content parity or accessibility. Failed check is diagnostic, not permission to fix.

Return requested change, actual applied state, before/after evidence, sampled routes/checks, unresolved issues/untested dimensions, rollback and owner decisions. No claim of universal compatibility.
