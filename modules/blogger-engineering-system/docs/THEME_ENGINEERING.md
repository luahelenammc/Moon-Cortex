<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Theme engineering: Blogger XML and template language

A Blogger theme is not an ordinary HTML page saved as XML. It is a structured template containing XML namespaces, Blogger-specific section and widget declarations, data expressions, conditional branches, reusable includables, CSS and scripts. Treating it as generic HTML is a reliable way to produce a file that looks plausible in an editor but fails to save or renders the wrong branch.

## 1. Establish the template generation

Before modifying a theme, inspect the actual root element, namespace declarations, head, body, skin block, sections, widgets, includables, scripts, external resources and conditional page logic. Do not assume a theme generation from its appearance or from a remembered default template.

Build a structural map:
- root namespace declarations and prefixes;
- head metadata, canonical links, feed discovery and font/resource imports;
- Blogger skin block and any template variables;
- body-level sections and their IDs;
- widget IDs, types, titles, lock and mobile/pageType settings;
- includable IDs and include call sites per widget;
- data expressions and conditional branches;
- CSS blocks, external stylesheets and inline styles;
- scripts, event handlers, observers and dynamic style injection;
- custom markup that belongs to the theme rather than to a post body.

Prefix spelling is not the semantic identity of an XML namespace. Namespace URIs are. Preserve declarations and use namespace-aware tooling when inspecting the document.

## 2. Blogger layout constructs

The official Blogger layout documentation describes a body composed of sections and widgets. A section represents an area such as header, main, sidebar or footer. A widget represents a page element such as a blog, page list, archive or link list.

| Construct | Responsibility | Inspection rule |
|---|---|---|
| b:section | Layout region and widget container | Preserve stable ID and section boundaries; inspect direct children |
| b:widget | Configurable Blogger page element | Preserve ID, type and settings unless the owner explicitly requests replacement |
| b:includable | Named reusable rendering fragment within a widget | Inventory IDs; preserve the main entry and referenced fragments |
| b:include | Invocation of an includable, optionally passing data and condition | Resolve name against the same widget and inspect call sites |
| b:if / b:elseif / b:else | Conditional rendering | Map the branch conditions and test both relevant outcomes |
| b:loop | Repeated rendering over a data collection or numeric range | Preserve variable and index scope |
| expr: attributes | Data-driven HTML attribute values | Preserve expression syntax and XML quoting |
| b:eval | Evaluated expression output | Inspect expression and output context |
| b:with | Scoped computed variable | Preserve its child scope and variable name |
| data: expressions | Blogger-provided data values | Confirm the value belongs to the current widget/page context |

A Blogger section should contain widgets rather than arbitrary layout markup. If the design requires custom markup, inspect whether it belongs before or after the section or in a suitable widget/includable. Do not insert arbitrary wrappers inside a section because they look convenient in the source.

Widget IDs are structural identities, not decorative labels. Blogger's help documentation notes that widget IDs must be unique and cannot simply be renamed in place. A delete-and-recreate operation can lose settings or break the relationship with the Layout UI. Treat widget identity as a protected invariant.

## 3. Includables and branch topology

Each widget's includable structure must be understood as a call graph. The main includable is the entry; other named includables are reached through include calls. A reusable fragment can be invoked multiple times with different data or only when a condition is true.

Before editing:
1. inventory includable IDs within each widget;
2. list each include call and its target name;
3. record data passed through the include;
4. record conditional expressions controlling the call;
5. trace the active rendering path for index, archive, item and static-page contexts;
6. compare any duplicate or similar body expressions before deciding whether they are intentional.

Do not remove a repeated data:post.body expression solely because it appears more than once. It may serve separate branches or different wrapper structures. A correct repair preserves the intended output in each route.

## 4. Data expressions and page context

Blogger documents data tags in forms such as data:name and data:name1.name2. The available values depend on the widget type. For the Blog Posts widget, documented values include post ID, title, body, author, URL, timestamp, labels, comment controls and other fields. The dateHeader value is only present for the first post in a same-day group, while timestamp exists for every post. That difference matters when synchronizing dates or building cards.

The globally available blog pageType identifies the current page context. The official documentation lists item, archive and index; other template examples also distinguish static pages. Inspect the actual template and current documentation rather than hardcoding a complete taxonomy from memory.

Expressions in attributes use expr: syntax. Their values are evaluated in Blogger's template context. Do not replace them with static HTML unless the task specifically calls for removing the dynamic behavior. Do not move an expression outside the widget or scope in which its data is defined.

## 5. XML correctness and minimal patching

XML requires properly nested elements and escaped character data. Literal ampersands and less-than signs cannot be used arbitrarily in element text or attributes; escape them as entities where required. CDATA sections allow character data containing markup-like characters, but cannot nest and terminate at the exact sequence ]]>. These rules apply even when the source is intended to contain CSS or JavaScript.

A safe edit procedure:
1. preserve the original bytes;
2. locate one exact anchor;
3. assert that the anchor occurs exactly once;
4. apply the smallest replacement;
5. inspect the diff and surrounding context;
6. parse the complete candidate with a hardened XML parser;
7. compare widget/section IDs, includable topology and data expression counts;
8. inspect the affected rendering branch;
9. preserve a reverse patch.

Do not parse and reserialize the entire theme automatically unless the serializer is known to preserve the syntax the theme relies on. Generic XML serialization may alter prefixes, comments, CDATA boundaries, whitespace or quote style. A semantically equivalent serialization can still be rejected by a platform-specific parser or disrupt a fragile template.

Prefer an XML-aware parser for inspection and a bounded textual patch for mutation. If an anchor is missing or occurs more than once, stop and map the source rather than widening the replacement.

## 6. CDATA, CSS and JavaScript blocks

CDATA is an XML syntax boundary, not a general instruction to wrap every style or script block. Some Blogger templates use comment-wrapped CDATA conventions around CSS or JavaScript. Other themes escape content or use external resources. Inspect the existing convention and the resulting serialized XML.

When changing CSS or JavaScript:
- preserve the existing wrapper style unless there is a demonstrated reason to change it;
- check for literal ]]>, which terminates CDATA;
- avoid introducing an unescaped ampersand or less-than sign into XML text;
- keep JavaScript string quoting and HTML attribute quoting separate;
- verify that the browser receives the intended CSS/JS text after Blogger renders the template;
- compare script/style tags and external resource references before and after.

Do not assume that a parser accepting the XML means the browser will execute the script correctly. Static XML, CSS/JS syntax and runtime behavior are separate gates.

## 7. Custom preview and stripTags logic

A common custom-theme failure occurs when a preview or excerpt function removes HTML tags but leaves the text content of style or script elements. The result can be CSS or JavaScript appearing in the index snippet even though the permalink looks normal.

For a custom excerpt pipeline, inspect the order of operations. A safer conceptual order is:
1. identify and remove HTML comments when they are not meant to appear;
2. remove complete style and script elements including their contents;
3. remove remaining markup while preserving intended text;
4. decode entities only in a controlled HTML-text context;
5. normalize repeated whitespace and non-breaking spaces;
6. apply the excerpt boundary without cutting an entity or breaking Unicode.

This is not a universal drop-in Blogger expression. The actual theme may use a platform helper, a custom function, or a rendered post body. Test the index preview and permalink separately. A local workaround such as moving an inline style block to the end of a post can be useful for diagnosis, but it is not a substitute for understanding the excerpt pipeline or validating all affected posts.

## 8. Structural regression

At minimum, compare before/after:
- root element and namespace URIs;
- b:skin count and location;
- section IDs and widget IDs;
- widget type and relevant settings;
- includable IDs and include references per widget;
- number and location of post-body expressions;
- conditional branches affecting the edited element;
- script/style blocks and external resources;
- canonical, feed, title and metadata output.

The offline audit helper checks a subset of these structural invariants. Its output is not a Blogger schema validation and does not prove that the platform will accept or render the template. See [QA and Regression](QA_AND_REGRESSION.md) and [References](REFERENCES.md).


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
