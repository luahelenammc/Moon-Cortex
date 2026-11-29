<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# CSS cascade and rendered DOM diagnosis

A stylesheet declaration is not the same thing as the style the reader sees. Blogger combines template CSS, Blogger skin variables, custom CSS, inline declarations, post-body markup, external stylesheets, media queries and sometimes JavaScript-generated styles. Diagnose the rendered result rather than editing the first matching selector.

## 1. Trace the rendered element

For the exact route and viewport where the defect occurs, identify the actual DOM element and its stable ancestors; the selector that matches it; the computed property value; the winning declaration and its source; specificity, origin and importance; inline styles; media/container conditions; pseudo-element state; animation or transition; and whether the element exists in the index, permalink, archive or mobile branch.

Record both the element and the route. A selector named .post-title may target several distinct components in different branches. A broad selector may fix the permalink and unintentionally change the index card.

## 2. Cascade diagnosis sequence

1. Inspect computed style. Confirm actual font, size, color, margin, padding, line-height, border, display and visibility.
2. Find the winning rule. Identify the stylesheet and exact declaration. Do not assume the last declaration in the file wins.
3. Check inheritance. A nested anchor, bold highlight or button label may inherit color from a parent.
4. Check shorthands. A later font shorthand can reset family, size, weight, style and line-height. A background shorthand can reset image, position or repeat.
5. Check inline styles. Post HTML and widget markup may carry style attributes that outrank ordinary theme declarations.
6. Check route conditions. The index may render a snippet wrapper that the permalink does not use.
7. Check generated styles. JavaScript may assign style attributes, add classes or update CSS variables after initial render.
8. Patch the smallest owning rule. Use a scoped selector or token; add !important only when a documented conflict cannot be solved more cleanly.
9. Recheck the full state matrix. Normal, hover, visited, focus, active, disabled, reduced-motion and responsive states may differ.

## 3. Scope and specificity

Prefer a selector scoped to a stable component and route wrapper over a global element selector. A declaration such as p { ... } can affect captions, quotes, lists, widgets, comments and embedded content. A declaration scoped to the article body is easier to reason about.

Use semantic classes or stable IDs when they already exist. Avoid selecting by text content, generated position or fragile nesting depth. Avoid changing Blogger's widget IDs or replacing platform-generated wrappers to obtain a convenient selector.

Use !important only after tracing the conflict. If necessary, record the competing rule, why a narrower selector is insufficient, which states/routes were tested and how the rule can later be removed. A stack of unexplained !important declarations is not a maintainable patch.

## 4. Typography as a role system

Define typography by role rather than arbitrary tag:
- article title;
- index-card title;
- section heading;
- article body;
- date and metadata;
- caption and figure text;
- quotation and callout;
- navigation and controls.

For each role, specify font family, size, weight, line-height, letter-spacing, color, margins and responsive behavior. A shared family does not guarantee visual parity: 14px and 18px remain different sizes. If the design requires the index date and permalink date to match, compare computed pixel sizes, not only font-family declarations.

Avoid a global reset that accidentally changes buttons, icon fonts or navigation. Keep line length, paragraph spacing and text contrast readable at narrow widths and browser zoom.

## 5. Whitespace and paragraph indentation

Separate visual indentation from stored content. A paragraph may have leading non-breaking spaces in its HTML, a CSS text-indent, margin or padding, or a combination. Applying a global indent while retaining manual indentation creates a double offset.

Inspect raw body HTML; identify which posts use the pattern; exclude code, poetry, preformatted blocks, quotations and intentional alignment; record a per-post baseline; remove only the exact artificial indentation authorized; add CSS indentation only to the intended prose class; verify lists, blockquotes, captions and first paragraphs. Do not globally strip whitespace or replace every non-breaking space.

## 6. Date and metadata parity

Date rendering has two independent concerns: typographic parity (family, size, weight, line-height, color and letter spacing) and content formatting (day/month/year order, separators, localization and whether the date is shown once per day or for every post).

Blogger's documented Blog Posts data includes dateHeader, present only for the first post in a same-day group, and timestamp, which exists for every post. A design that needs a date on each card may require the latter or a different branch. Do not substitute a date field without understanding its grouping semantics.

## 7. Link and highlight interactions

Legacy content may use bold markup as a visual highlight rather than ordinary emphasis. A nested link can inherit a dark foreground that becomes unreadable against the highlight background. Test bold text without a link, a link inside bold text, bold text inside a link, normal and visited states, hover and keyboard focus, and dark/light highlight variants.

Preserve link affordance, underline/focus cues and the highlight's intended meaning. Do not remove the background or flatten markup merely to fix contrast.

## 8. Index versus permalink

If a declaration works on the permalink but not the index, inspect the DOM rather than increasing specificity blindly. The index may contain a snippet element, a different wrapper, a preview transformation or a card-specific title/date selector. A global rule can appear to work because it changes the wrong ancestor.

Use [Index and Permalink Parity](INDEX_PERMALINK_PARITY.md) to build the route matrix. Use [Editorial Design](EDITORIAL_DESIGN.md) for the type scale and [Color and Motion](INTERACTION_COLOR_AND_MOTION.md) for article accents and animated controls.

## 9. Performance and maintainability

Prefer CSS to JavaScript when the desired behavior is presentational. If a script is needed, keep it idempotent, scoped, bounded and tolerant of missing elements. Avoid polling loops and broad mutation observers. If dynamically inserted cards require observation, scope the observer to the smallest container, avoid repeated full-document scans, and disconnect when the route changes or the target is no longer needed.

Test slow font loading, image loading, late-added cards and no-JavaScript fallback where relevant. Do not execute unknown scripts from a third-party theme simply to inspect them.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
