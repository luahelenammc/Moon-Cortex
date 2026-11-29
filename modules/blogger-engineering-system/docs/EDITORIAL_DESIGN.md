<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Editorial design: reading comfort without erasing identity

A legacy blog is an authored publication, not a blank canvas. Modernization should improve reading, navigation and accessibility while preserving the visual identity and semantic decisions that still matter. The objective is not to make every blog look like a generic SaaS landing page.

## 1. Begin with the publication's existing grammar

Inventory title and subtitle hierarchy; body font, line length and paragraph rhythm; heading levels and spacing; date and author metadata; quotes, citations, captions and footnotes; lists, tables, image galleries and embeds; callouts, highlighted phrases and rating boxes; links and visited states; page navigation, expand buttons and reading controls; mobile layout, menus and sticky elements; and intentional color, texture, borders, animation and iconography.

Classify each pattern as preserve, refine, replace, remove or unknown. Unknown is a valid state until the owner or evidence resolves it. Do not flatten a legacy component merely because its markup is unusual.

## 2. Typography roles

Define a role system rather than styling every HTML tag independently.

| Role | Main decisions |
|---|---|
| Display title | Typeface character, weight, scale, line-height, tracking and wrapping |
| Article body | Readable family, comfortable line-height, paragraph spacing and line length |
| Section heading | Clear hierarchy, margins and semantic heading level |
| Metadata/date | Compact size, contrast, family, alignment and consistent formatting |
| Caption | Smaller but still legible, line-height and relation to media |
| Quote/callout | Distinction from body text without relying only on color |
| Navigation/control | UI type scale, hit area, focus and hover states |

Choose typefaces for the actual language and glyph coverage. Verify that the font file loads in the browser and that fallback behavior remains acceptable. A CSS font-family declaration does not prove that the font was downloaded or used.

Use responsive sizing carefully. A fluid title can be useful, but the body should remain stable and readable. Test 320–390 CSS px mobile widths, tablet widths, desktop widths and browser zoom. Keep line length comfortable; avoid forcing very wide body paragraphs simply because the desktop viewport allows it.

## 3. Paragraph rhythm and one-line paragraphs

Do not use a rule such as “every paragraph must be at least two lines.” Line count depends on viewport width, font metrics and content length. A paragraph can occupy one visual line on desktop and three on mobile. A short paragraph can also be deliberate.

For editorial review, classify paragraph structure using the HTML and the text:
- **intentional short paragraph:** a rhetorical beat, aphorism, transition, dialogue turn or emphasis;
- **continuation fragment:** a sentence or syntactic unit split across adjacent paragraph nodes without an evident rhetorical reason;
- **accidental empty/near-empty block:** a blank or nearly blank paragraph used as spacing;
- **layout artifact:** spaces, non-breaking spaces or manual line breaks inserted to imitate CSS;
- **unknown:** insufficient context to decide safely.

When the user asks for cohesion, review the whole requested set and record every candidate. Merge only where the semantic and rhetorical relationship is clear. Preserve punctuation, capitalization, quotation boundaries, lists, headings, intentional pauses and blockquotes. Never use a DOM paragraph count as a quality score.

## 4. Color roles and design tokens

Separate color roles: institutional brand; article identity/accent; title foreground; body text; link foreground; dark highlight; light highlight; surface/background; border/divider; focus indicator; and navigation and pagination.

A color sampled from a banner or hero image can be a useful source for an article accent, but it is not automatically suitable for body text. Derive readable foregrounds separately and calculate contrast for each actual pair. A manual editorial override should remain a separate value from the automatic color source so that removing the override restores the automatic result rather than overwriting it.

Use stable article identity such as a post ID or canonical permalink as the mapping key. Titles can change and images can be replaced. Validate color strings before applying them and define a fallback for missing or malformed values. Document when the palette should be refreshed, for example after the source image changes.

## 5. Contrast and accessibility

Use WCAG 2.2 as a reference for contrast, reflow, keyboard access and focus visibility. For ordinary text, the usual AA contrast threshold is 4.5:1; large text has a 3:1 threshold. Do not assume that a dominant image color is a readable foreground. Test links on highlights, visited links, disabled states, focus rings and controls separately.

Accessibility is not achieved by a single contrast calculation. Check semantic headings, link purpose, alt text, keyboard order, visible focus, touch target size, zoom, reduced motion and text reflow. Do not use color as the only indicator of state.

## 6. Responsive editorial behavior

Test more than one desktop screenshot. At minimum, inspect a narrow phone, a wider phone, tablet and desktop. Check body width and line length; title wrapping and overlap; image scaling and cropping; table overflow and scroll affordance; navigation and pagination; button size and touch target; date and metadata wrapping; fixed/sticky controls obscuring content; and focus and hover behavior on touch-capable devices.

A table should usually scroll within a bounded wrapper rather than force the whole page to overflow horizontally. Images should retain meaningful crop and alt text. A mobile-specific Blogger widget branch may differ from a CSS media query; inspect both.

## 7. Preserve authorship and legacy semantics

A bold element may function as a highlighted phrase; a blockquote may carry a citation; a line break may be deliberate poetry or dialogue. Preserve the author's intended structure. If semantic HTML is improved, retain the visual and accessibility role. Do not silently rewrite prose while performing a theme-only task.

## 8. Design review deliverable

A useful design proposal contains current visual inventory and screenshots/DOM observations; design intent and protected identity; type-role table and responsive scale; color-role and contrast map; component inventory and route coverage; proposed selectors/tokens; before/after examples; accessibility and motion checks; rollback plan and unresolved decisions.

See [CSS Cascade](CSS_CASCADE_AND_RENDERED_DOM.md), [Index/Permalink Parity](INDEX_PERMALINK_PARITY.md), [Color and Motion](INTERACTION_COLOR_AND_MOTION.md) and [QA](QA_AND_REGRESSION.md).


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
