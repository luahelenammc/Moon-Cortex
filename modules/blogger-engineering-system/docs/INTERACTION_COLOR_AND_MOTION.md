<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Article accents, controls, color tokens and motion preservation

A blog may use color as part of its editorial identity. A per-article accent can connect a banner, title, links, highlights and controls across the index and permalink. That does not mean every element should use the same raw color, nor that the site navigation should inherit each article's palette.

## 1. Separate color roles

Keep independent tokens for institutional brand; page navigation and pagination; article accent; article title foreground; ordinary body text; link foreground; dark highlight background; light highlight background; button border and label; focus ring; animated ring/glow; and disabled and hover states.

A common failure is to reuse one accent for all foregrounds. A saturated banner color may work as a border but fail as body text. Derive readable foregrounds separately and test each actual pair and state.

## 2. Stable article identity

A per-article map should be keyed by a stable post identifier or canonical permalink. Do not key by title alone: titles can change, be duplicated or contain characters that are awkward in a selector. If the permalink is used, normalize it consistently and preserve the canonical path.

An automatic color source can be stored separately from the manual override:
- **automatic:** a reviewed color derived from a banner or selected editorial palette;
- **manual override:** a deliberate owner-selected color for one article;
- **fallback:** a known safe accent when neither is available.

Precedence is valid manual override → valid automatic color → fallback. Removing a manual override must reveal the unchanged automatic value. Do not mutate the automatic palette just because a manual exception was added.

A color value should be validated before it is inserted into CSS. A simple hex token accepts exactly #RRGGBB. Invalid, empty or malformed values fall back safely. Keep the source map local to the publication and do not upload private image assets to an external color service without permission.

## 3. Banner-derived palette workflow

When an article banner is used as a color source:
1. identify the exact image associated with the article;
2. inspect the dominant and supporting colors;
3. choose an accent that reflects the image without requiring it to be a readable foreground;
4. derive title/link/highlight colors separately;
5. calculate contrast for the actual text/background pair;
6. store the reviewed automatic value against stable article identity;
7. compare the index card and permalink;
8. refresh only when the banner or editorial intent changes.

Do not resample on every page render. A stored palette gives consistent output and makes changes auditable. A banner can contain several colors; choosing one is an editorial decision, not a claim that the image has one objectively correct accent.

## 4. Nested links and legacy highlights

Legacy post HTML may use bold tags for a colored highlight. A link inside that bold element can inherit the wrong foreground; a bold element inside a link can create the reverse specificity problem.

Test bold/highlight with plain text; anchor nested inside bold; bold nested inside anchor; visited anchor; hover and keyboard focus; and dark and light highlight surfaces.

Preserve link affordance, underline or another non-color cue. Set the nested foreground at the correct scope and check visited/focus states. Do not flatten bold markup or remove the highlight to fix one contrast failure.

## 5. Separate article controls from navigation

A button inside an article may use that article's accent. Pagination and global page navigation should normally use a site-level brand token. These are different semantic roles. A card's per-article accent should not recolor the site's global navigation unless the design explicitly requires that.

If the same article control appears in the index and permalink, pass the same article identity token to both render branches. If the card is dynamically inserted, initialize it idempotently and avoid rescanning the whole document.

## 6. Preserve animation while changing color

A color correction must not silently delete a working animation. Inspect the element border/background; pseudo-elements such as ::before and ::after; keyframe declarations; animation-name, duration, timing function, delay, iteration and fill mode; transition declarations; hover, focus, active and disabled states; and reduced-motion behavior.

If the animation ring is still the old color, the stale value may live in a pseudo-element or keyframe rather than the button's main border. Route all color-bearing declarations through the intended token while preserving motion parameters. Change the animation itself only when the request asks for a motion change.

## 7. Example token contract

~~~css
.article-card {
  --article-accent: #9B5A36;
  --article-link: #6D3D2A;
  --article-highlight-bg: #3D2A25;
  --article-highlight-fg: #FFFFFF;
}

.article-card .expand-button {
  border-color: var(--article-accent);
  color: var(--article-accent);
}

.article-card .expand-button::after {
  border-color: var(--article-accent);
  animation: article-pulse 1.4s ease-out infinite;
}

.site-pagination {
  --navigation-accent: #7655A8;
}
~~~

This is illustrative rendered CSS, not a complete Blogger theme. Validate its XML embedding and selector scope before use.

## 8. Accessibility and reduced motion

Check contrast for text, icons, borders and non-text controls. A decorative ring may be low contrast, but the actual control still needs a visible boundary and focus indicator. Use keyboard-accessible buttons/links and visible focus styles. Respect the user's reduced-motion preference; the reduced-motion rule should reduce or stop animation without hiding essential state.

## 9. Acceptance tests

- manual override wins over automatic;
- removing manual override restores the unchanged automatic value;
- invalid color falls back safely;
- same article identity produces consistent index/permalink accent;
- pagination remains on the site token;
- nested and visited links remain readable on highlights;
- animation name, duration, easing and behavior remain unchanged after a color-only patch;
- reduced-motion mode is honored;
- no hard-coded stale color remains in pseudo-elements or keyframes;
- a missing banner or mapping does not break rendering.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
