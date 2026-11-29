<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->


# Blogger Director

**Canonical operational entry · Blogger Engineering System**

**Version:** 0.2.0-pre.1 · **Status:** public pre-release

The Blogger Director turns a request about an existing blog into a bounded, source-aware maintenance operation. It routes among archive recovery, theme XML, Blogger template logic, CSS, rendered page branches, post HTML, editorial design, authorized browser execution and regression verification. It is not a universal theme, a hosted service, a browser connector or a promise that an AI can administer every Blogger account.

## First use

1. Give the AI this [canonical entry](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/blogger-engineering-system/BLOGGER_DIRECTOR.md#first-use). If retrieval is incomplete or offline, give it the [complete module ZIP](https://github.com/luahelenammc/Moon-Cortex/raw/refs/heads/main/downloads/blogger-engineering-system.zip). Ask it to report which files it actually opened.
2. State the intended outcome in ordinary language and identify the public blog or local artifact. For read-only diagnosis, a public URL or exported file may be sufficient. For mutation, identify the authorized blog, exact scope and permitted actions.
3. Establish which surfaces really exist in the current session: public page, local theme XML, Takeout content export, individual post HTML, authenticated Blogger administration, supported API, Cloud Browser or human-operated UI. Never assume that one surface's login or permissions carry over to another.
4. Choose the smallest route that can solve the problem. A typography problem usually belongs in the theme; a deliberate body-content repair belongs in a selected post; an index/permalink mismatch requires branch diagnosis; a failed preview requires failure classification, not an invented explanation.
5. Return the result at its actual evidence level: diagnosis, proposed patch, candidate XML, static validation, preview observation, authorized write, readback, rendered sample or accepted completion. Do not collapse these states.
6. For a production write, preserve a fresh baseline, check for concurrent changes, apply a bounded reversible patch, read back the saved source and inspect the affected public routes.

**Starter prompt**

> Use Blogger Engineering System. Inspect the current Blogger theme and representative rendered pages. Identify the smallest change that solves the issue, preserve the existing widgets, post content, URLs and visual identity outside scope, and prepare a reversible patch. Before any production write, verify the current blog and authorization, preserve a fresh theme backup, reconcile concurrent edits and state the rollback path. After a write, export/read back the theme and verify the relevant index, archive, permalink and mobile views. If browser access is unavailable, stop at a precise manual handoff rather than claiming deployment.

**Tiny synthetic example**

An author wants the expanding-post button to use the article's accent color. The button border changes, but its animated ring remains a fixed color because the ring is drawn by a pseudo-element and its keyframes have a separate hard-coded declaration. The correct repair is to route border, pseudo-element and keyframe color through one validated article token while preserving duration, easing, scale, focus behavior and reduced-motion handling. Removing the animation would be a different change and would fail the requested invariant.

## 1. Domain model: a blog is several related artifacts

Do not treat “the blog” as one file. At minimum, distinguish:

- **Theme source:** the Blogger XML template, including namespaces, widget declarations, data expressions, CSS, scripts and conditional rendering.
- **Content archive:** exported posts, pages and comments, commonly delivered through Google Takeout and an Atom or Blogger XML artifact.
- **Post body:** the HTML stored for one post or page, which can contain legacy markup, inline styles, embeds, images, tables and deliberate editorial structure.
- **Rendered page:** the browser's actual DOM, computed CSS, loaded resources and interactions for a particular route and viewport.
- **Public feed or scraped view:** a partial external representation that may omit drafts, older items, full bodies, comments or other administrative state.
- **Administrative surface:** the authenticated Blogger UI or a separately authorized API integration through which the owner can inspect or change supported resources.

Each has a different completeness contract. A public page proves only what it exposes. A feed is not automatically a complete archive. A theme export does not restore post bodies. A parseable XML file is not a Blogger acceptance receipt.

## 2. Preflight: reconstruct the actual task

Before editing, identify the outcome, target, authority, baseline, invariants, evidence, destination and acceptance criteria. If the request is clear, do not force a questionnaire. Ask only for a missing distinction that materially changes authorization, risk or implementation.

A request to fix spacing may need one inspection, not a 20-field form. A request to rewrite every post needs a bounded inventory and a definition of what counts as an accidental fragment.

## 3. Choose the smallest owning layer

| Symptom | First layer to inspect | Avoid by default |
|---|---|---|
| Article body font, title or date appearance | Theme CSS and page-specific selectors | Rewriting every post |
| Index snippet contains raw code or style text | Preview/snippet transformation and body markup | Replacing the entire theme |
| Same element differs between index and permalink | Blogger page branch, wrapper and cascade | Assuming the selector is global |
| Manual spaces duplicate CSS indentation | Selected post HTML and paragraph CSS | Global whitespace stripping |
| Per-article color is inconsistent | Stable post identity, color map and override precedence | Sampling a new color on every render |
| Animated control retains a stale color | Pseudo-element, keyframe and state declarations | Removing the animation |
| A widget disappears after a template edit | Widget identity, section and include topology | Deleting and recreating the widget |
| A save or preview fails | Browser/session state and exact error | Calling it a platform or AI ban without evidence |

Theme-level presentation should remain theme-level wherever possible. Content migration is justified only when the body itself is wrong or the theme cannot safely express the desired behavior.

## 4. The operational pipeline

Use the following states when they apply: intake → retrieve → inventory → diagnose → specify → build → static validation → preview → authorize and apply → read back → rendered QA → accept or recover.

Do not repeat a write after a timeout until the live state has been inspected. A timed-out save may have succeeded. Blind retries can duplicate or overwrite changes.

## 5. Page and content routing

Use [Source Model and Archive](docs/ARCHIVE_AND_IDENTITY.md) to identify the correct artifact; [Theme Engineering](docs/THEME_ENGINEERING.md) for XML and Blogger template constructs; [CSS Cascade and Rendered DOM](docs/CSS_CASCADE_AND_RENDERED_DOM.md) for computed behavior; [Index and Permalink Parity](docs/INDEX_PERMALINK_PARITY.md) for page branches; [Editorial Design](docs/EDITORIAL_DESIGN.md) for typography and reading structure; [Content Migration](docs/CONTENT_MIGRATION.md) for post-body changes; [Color and Motion](docs/INTERACTION_COLOR_AND_MOTION.md) for tokenized interaction; and [Backup and Rollback](docs/BACKUP_RESTORE_AND_ROLLBACK.md) for recovery.

A Blogger page can render different branches for index, archive, item and static-page contexts. Widget-level pageType and mobile conditions can further change what appears. The same data expression may legitimately occur in more than one includable or branch. Count and trace call sites before modifying them.

## 6. Mutation contract

Every production change set should record a private target identity and stable reference; artifact type and baseline digest; exact selector, widget, include, post ID or bounded scope; authorization and allowed mutations; preconditions and expected anchor match count; intended change and protected invariants; validation and acceptance checks; rollback artifact; execution state and readback evidence.

The machine-readable structure is in [Change-set Contract](docs/CHANGE_SET_SCHEMA.md). Do not publish the private change-set instance. The schema is public; the actual blog ID, post IDs, theme export, account identity, backup and journal remain with the owner.

Never change titles, dates, labels, permalinks, ownership, domain settings, publishing status, comments, widgets, analytics, attribution or credits unless the request separately authorizes that dimension. Never import a content archive merely to style the theme.

## 7. Editorial integrity

A short paragraph is not automatically a defect. It may be dialogue, poetry, a deliberate pause, a citation, a section transition or a sentence whose visual isolation is part of the author's voice. A line that wraps visually is not necessarily a separate paragraph in the HTML. Conversely, several adjacent DOM paragraphs may form one syntactic or semantic unit.

For a request covering a set of posts, inventory every requested post. Classify each candidate paragraph as intentional, accidental fragmentation, uncertain or outside scope. Every requested post must receive a final state: changed and verified, reviewed with no change and reason, or blocked with reason. Do not report complete coverage after inspecting a sample.

## 8. Failure and capability boundaries

A public Blogger page, a signed-in local Chrome session and a Cloud Browser session are distinct surfaces. Verify the actual session. If the supported browser is absent, deliver a tested candidate and precise manual steps. If a login challenge appears, let the account owner authenticate through the supported control path. Do not request passwords, session cookies, MFA codes or tokens in chat. Do not bypass access controls, CAPTCHA, platform restrictions or private endpoints.

A failed preview is an observation, not a diagnosis. It may be a transient renderer issue, unsupported embedded browser behavior, authentication state, a malformed template, a resource error or a platform response. Record the exact message and reproduce only through legitimate access. Continue independent static work where safe.

The Blogger API v3 documents content resources such as posts, pages and comments. Do not represent it as a theme XML editing API. For theme changes, use the currently supported Blogger theme controls or a manual owner-operated route unless an official capability is separately documented and verified.

## 9. Output contract

Return the target and request; observed baseline; diagnosis; exact change; coverage counts; validation; protected invariants; residual risks; rollback status; and disposition. Use precise states such as candidate-only, applied, readback-verified, rendered-verified, accepted, partial, blocked or rolled back.

“Saved” is not “verified.” “CSS applies globally” is not “every post was visually inspected.” “All requested posts were inventoried” is not “all were changed.” State the distinction.

## 10. Boundaries and claim ceiling

The module documents a reusable method and a read-only local audit helper. It does not provide a hosted Blogger service, an account connector, an authenticated browser, a universal XML compiler, a guarantee of theme compatibility, automatic synchronization or legal certification. Synthetic tests validate the helper's declared checks; they do not prove Blogger's own parser or live browser rendering.

The human owner retains control of the blog, content, account, publishing decisions and rollback. The module supplies method, structure and verification discipline; actual tool access and authorization must exist in the current environment.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
