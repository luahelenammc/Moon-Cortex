<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Editorial design and legacy components

Modernization is not replacement by default. Reconstruct site identity and author preferences. Preserve intentional flourishes. Choose type roles: display title, body, section heading, date/metadata, caption and UI. Select responsive scale, fallbacks, comfortable line lengths/spacing and legible contrast; verify computed metrics and loaded fonts. Serif versus sans-serif is a contextual choice.

## Cross-view parity

Compare title family, weight, scale, line-height, color and decoration; preview body; date family, size and color; spacing, paragraph indentation and controls/motion across permalink, home, archive/label and mobile. Shared tokens govern intended parity. Different sizes may be deliberate; do not confuse same font with same size. When dates must match, verify computed pixel sizes. Check wrapping and truncation.

Global CSS can replace artificial indent pseudo-content or manual leading spaces; avoid double indent. Scope text-indent to paragraphs, excluding headings, quotes, lists, captions and widgets. Remove spaces in post HTML only when authorized and distinguish purposeful formatting. Do not merge short paragraphs mechanically.

## Legacy compatibility

Inventory prose, section headings, inline emphasis, colored highlights, callouts, ratings, links, notes, figures, responsive tables, galleries/lightboxes, quotes and custom embeds. Map each to scoped adapter, invariant and sentinel. A legacy b element may mean visual highlight; strong may mean ordinary bold. Do not flatten them. Check links inside highlights for contrast including visited/hover/focus; preserve padding and shape unless requested. Scope overflow to table wrapper rather than whole page. Preserve IDs, destinations and content.

## Article accent system

When appropriate, derive a stored base color from authorized hero imagery or editorial choice. Key by stable post ID or normalized permalink, not mutable title or thumbnail. Validate six-digit hex. Keep author overrides separate: valid manual override > stored automatic base > intentional fallback. Removing override restores automatic behavior. Distinguish stored palette from real-time sampling. Recalculate when imagery or intent changes; no unauthorized external image transfer.

Derive distinct tokens for links, titles, dark highlights and controls. Use relative luminance for contrast; verify actual pairs and states (WCAG AA normally 4.5:1 normal text, 3:1 large text; applicable non-text contrast separately). Dominant imagery color need not be readable.

Apply same article identity to permalink and corresponding index cards; map canonical links and handle dynamic card additions without uncontrolled observation. Page navigation can use a separate brand token. Pass scoped color to fill, border, glow, pseudo-elements, keyframes and hover/focus states. Inspect hard-coded colors across layers. Preserve animation, speed, easing and shape unless motion is the target. Honor reduced-motion and keyboard focus. Maintain a manual override guide and fallback for new posts.

Use actual before/after renderings. Examine readability, wrapping, content parity, contrast, interactions and whether the site retains its identity. Sampled contrast is not full accessibility conformance. See [QA](QA_AND_REGRESSION.md) and [examples](../examples/SYNTHETIC_CASES.md).
