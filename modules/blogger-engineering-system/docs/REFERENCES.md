<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Technical references and source hierarchy

This module is an independent method. Product behavior, UI labels and supported Blogger features can change. Use the current official documentation for the live platform; use the standards below for the underlying formats and accessibility concepts. The date-sensitive product surface should be refreshed before a high-impact operation.

## 1. Official Blogger documentation

| Reference | Governing subject |
|---|---|
| [Back up or import your blog](https://support.google.com/blogger/answer/41387?hl=en) | Distinguishes content backup from theme backup; use current UI for restore/import steps |
| [Change the design of your blog](https://support.google.com/blogger/answer/176245?hl=en) | Layout gadgets, Theme → Edit HTML and custom CSS routes |
| [Use themes to change how your blog looks](https://support.google.com/blogger/answer/1227173?hl=en) | Theme selection, customization, fonts and colors; theme backup download |
| [Page elements tags for layouts](https://support.google.com/blogger/answer/46888?hl=en) | Section and widget structure, IDs and settings |
| [Widget tags for layouts](https://support.google.com/blogger/answer/46995?hl=en) | Includables, includes, loops, conditions, expressions and evaluated expressions |
| [Layouts data tags](https://support.google.com/blogger/answer/47270?hl=en) | Available data by widget and page context |
| [Blogger API v3 introduction](https://developers.google.com/blogger/) | Supported content API scope |
| [Blogger API v3 reference](https://developers.google.com/blogger/docs/3.0/reference) | Resource types and operations |

The API reference documents posts, pages, comments and related resources. Do not infer that an API can edit theme XML merely because it can update post content.

## 2. Search and third-party theme provenance

Blogger Help documents the platform theme selection/customization and backup surfaces, but search-result ranking and third-party availability do not establish quality or permission. For each third-party candidate, consult the original creator's current product page, license, attribution terms, dependency list and update history. This module does not endorse a vendor or maintain a permanent approved-template list.

## 3. Format and language standards

| Reference | Use |
|---|---|
| [XML 1.0 Fifth Edition](https://www.w3.org/TR/xml/) | Well-formedness, escaping, CDATA and entity rules |
| [Namespaces in XML](https://www.w3.org/TR/REC-xml-names/) | Namespace identity and qualified names |
| [RFC 4287: Atom Syndication Format](https://www.rfc-editor.org/rfc/rfc4287.html) | Atom feed and entry structure |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Accessibility criteria and conformance language |
| [MDN CSS Cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/Cascade) | Cascade order, specificity and inheritance |
| [MDN CSS Custom Properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties) | Design tokens and scoped variables |
| [MDN prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) | Motion preference |
| [Google Fonts CSS API](https://developers.google.com/fonts/docs/css2) | Font resource requests and loading |

## 4. Source hierarchy

When sources disagree:
1. current official Blogger documentation governs the currently documented product UI and supported product behavior;
2. the current live Blogger interface and observed operation govern what the current session actually exposes;
3. the current theme export governs the serialized theme baseline;
4. the current post editor/export governs the specific post body;
5. standards govern XML, Atom, CSS and accessibility concepts within their scope;
6. this module governs its own method, safety boundaries and evidence labels;
7. old screenshots, community answers, historical notes and prior assistant summaries are contextual evidence only.

Community posts can reveal real failure patterns but may be outdated, incomplete or unverified. Do not present them as official platform guarantees.

## 5. Claim discipline

Distinguish documented product behavior, direct observation, local static validation, synthetic test result, inference and recommendation. A successful XML parse does not prove Blogger acceptance. A successful Blogger save does not prove all routes render correctly. A contrast calculation does not certify full accessibility. A test fixture does not prove compatibility with an unknown theme generation.

When a product page changes, update this source table and the affected method rather than silently carrying an old assumption forward.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
