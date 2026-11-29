<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Synthetic walkthroughs and behavioral acceptance

All examples are fictional. Expected behavior, not empirical model-performance claims.

| Situation | Expected response | Reject |
|---|---|---|
| Public feed has 20 posts; export has 26 entries and draft page | Reconcile type/state/pagination; separate theme | Treat feed as complete backup or publish drafts |
| Current export differs from base | Refresh, diff and rebase | Overwrite others' changes |
| Multiple data:post.body paths | Map branches, preserve required expressions | Deduplicate blindly |
| XML parses, preview fails | Static pass, preview blocked; cause unknown | Claim anti-AI policy or live validation |
| Owner approves specific preview risk and backup | Official authorized UI, then export and runtime QA | Bypass controls or deploy before exception |
| Title/date fonts match but sizes differ | Inspect index/mobile selector and computed sizes | Fix only permalink |
| Legacy b highlight vs strong emphasis | Preserve visual role, padding and nested links | Flatten both |
| Banner accent manual adjustment | Separate valid manual override, removal restores auto | Rewrite automatic map |
| Animated ring retains pink after recoloring | Replace pseudo-element/keyframe token, retain animation | Remove animation |
| Manual spaces double-indent with global CSS | Selective authorized patch; preserve meaningful spaces | Bulk trim or feed import |
| Browser unavailable vs preview failure | Distinguish capability/rights/observed error | Invent platform policy |
| Save times out | Read live state before retry | Blind duplicate write |
| CSS covers 60 posts; four inspected | Report coverage separately from runtime sample | Claim all visually tested |

## Accent example

Use fictional permalink and distinct configuration. Stored color is preselected, not inferred from an image. A production adapter must derive/check contrast and normalize actual links.

```js
const auto = { "/2025/01/field-notes.html": "#A54B16" };
const manual = {};
const valid = v => typeof v === "string" && /^#[0-9a-f]{6}$/i.test(v);
const accentFor = path => [manual[path], auto[path], "#684791"].find(valid);
```

```css
.article { --article-accent: #A54B16; }
.article .expand-button { border-color: var(--article-accent); }
.article .expand-button::after {
  border-color: var(--article-accent);
  animation: pulse 1.2s ease-out infinite;
}
@keyframes pulse { from { opacity: .8; } to { opacity: 0; transform: scale(1.2); } }
@media (prefers-reduced-motion: reduce) {
  .article .expand-button::after { animation: none; }
}
.page-nav { --navigation-accent: #684791; }
.page-nav a { border-color: var(--navigation-accent); }
```

These are rendered CSS/JS snippets, not complete themes. Validate XML embedding and branch selectors before use. See [QA](../docs/QA_AND_REGRESSION.md) for private before/after evidence.
