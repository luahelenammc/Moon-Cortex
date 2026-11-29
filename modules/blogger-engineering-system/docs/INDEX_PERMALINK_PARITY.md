<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Index, archive, search and permalink parity

A Blogger publication is not one page rendered repeatedly. The index, archive, label/search result, item permalink and static page can take different template branches and expose different data. A visual change is complete only when the routes that own the component have been identified and checked.

## 1. Page contexts

The global Blogger data includes a pageType indicator. Official data-tag documentation describes item, archive and index values; template examples also distinguish static pages. Widget declarations can have pageType and mobile settings that further constrain rendering. The current template and current official documentation govern the actual values and behavior.

Build a route inventory before editing: home/index; older/newer index pagination; archive month or year; label page; search result; individual post permalink; static page; mobile rendering for each relevant route; and custom landing pages that reuse the blog widget. Not every blog needs every route tested in every task. State which routes are in scope and why.

## 2. Branch map

For the component under repair, trace the widget and its pageType/mobile settings; the main includable; every include call that can produce the component; conditional expressions and pageType values; available data fields; the DOM wrapper and emitted classes; and any snippet or preview function used on index-like routes.

Create a compact table:

| Route | Widget/branch | Data source | Rendered wrapper | In scope? |
|---|---|---|---|---|
| Index | Blog main → card include | post title, timestamp, snippet | article-card | yes |
| Item | Blog main → full post include | post title, body, timestamp | article-full | yes |
| Archive | Blog archive branch | archive entry and post list | archive-list | conditional |
| Static page | page branch | page title and body | page-content | no |

The names above are synthetic. Replace them with observed names from the actual theme.

## 3. Do not deduplicate by visual similarity

Two copies of a data:post.body expression may be necessary because one belongs to the full item route and another to a preview or conditional wrapper. Likewise, the same title can be rendered in a card and a permalink with different markup. Before removing or consolidating anything, prove that the two branches are equivalent in data, visibility and intended route.

A structural audit can count expressions and include paths. It cannot infer the intended design. Human review of the actual branch and rendered page remains necessary.

## 4. Preview transformations and excerpt safety

Index pages often render a summary or snippet rather than the full post body. Custom themes may transform HTML to text, truncate by word count or choose an image. These operations can expose defects not visible on the permalink.

Inspect whether the preview pipeline strips tags but leaves style/script text; preserves comments; decodes entities too early or twice; truncates in the middle of a tag or entity; drops intentional paragraphs or line breaks; selects the wrong first image; includes a hidden block, caption or embedded widget; or uses a fixed character count that produces awkward fragments.

A custom tag-stripping routine should remove non-content blocks such as style and script, including their contents, before generic tag removal. Then normalize whitespace and apply the excerpt limit in a controlled text representation. This is a design pattern, not a universal Blogger built-in. Verify the actual rendered snippet.

## 5. Typography and spacing parity

A component can inherit different rules in each route. Compare font family; computed font size in pixels; weight and style; line-height; color and decoration; margins and padding; max-width and text wrapping; responsive visibility; and focus/hover state.

If the index date looks larger than the permalink date, inspect both selectors and computed font-size. Matching font-family is insufficient. If a post title appears twice in the index but once on the permalink, inspect whether both the card title and post-body heading are rendered. Do not solve duplication by hiding content on every route without checking the underlying markup.

## 6. Route-aware CSS tokens

Use a shared token when the same semantic component should have the same appearance across routes. Use separate tokens when the components have different jobs. An article accent can be shared between a permalink and its index card, while page navigation can use a separate brand color.

Keep route-specific wrappers explicit: shared article identity token; index card spacing and truncation; permalink reading width and paragraph rhythm; archive metadata and grouping; mobile navigation and touch targets. A route-specific correction should not accidentally affect the whole site.

## 7. Acceptance matrix

| Check | Index | Archive/label | Permalink | Static page | Mobile |
|---|---|---|---|---|---|
| Correct title/date | observed | observed or N/A | observed | N/A or observed | observed |
| Correct typography | observed | observed or N/A | observed | N/A or observed | observed |
| No leaked style/script text | observed | observed or N/A | observed | N/A or observed | observed |
| Links and buttons work | observed | observed or N/A | observed | N/A or observed | observed |
| Color and contrast | observed | observed or N/A | observed | N/A or observed | observed |
| No content duplication/loss | observed | observed or N/A | observed | N/A or observed | observed |

Use not_applicable only with a reason. Use not_tested when the route was not inspected. Do not convert an untested route into a pass because it shares a stylesheet.

## 8. Coverage language

Distinguish template coverage (a global rule is present in the shared theme), route coverage (the relevant page branches were inspected), sample coverage (a representative set of posts/pages was visually checked) and record coverage (every requested post/page was individually inventoried and checked).

A global CSS change may have broad template coverage while route and record coverage remain sampled. Report the dimensions separately.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
