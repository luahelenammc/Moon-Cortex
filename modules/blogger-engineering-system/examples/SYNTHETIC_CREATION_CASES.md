<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Synthetic Blog Creation Cases

These cases exercise the new conceptual and template-discovery routes. Names, projects and candidate templates are fictional. They show decision paths, not prescriptions or evidence of audience success.

## Case A · The archive that does not need to become a brand

**Starting point:** A writer has a large folder of short notes and essays. They want a durable place for work but feel uneasy about turning it into a public persona or promising a schedule.

**Concept path:** The primary relation is writer-to-archive; a secondary reader relation remains open. Candidate forms include essays and selected notes. Anti-goals include daily cadence, monetization and personal-life disclosure. The navigation requirement is a readable chronological archive with optional topic labels. The brief stays `provisional` because the writer has not decided which notes should be public.

**Engineering implication:** Do not lead with a marketing home page, newsletter capture or comments. Search for a Blogger template that supports long-form reading, dates, labels and a simple archive. Keep an introductory page optional. Prototype with synthetic or already-public writing before importing private notes.

**Completion state:** Concept brief drafted; privacy/content selection remains a user decision. No blog is created or populated by this method.

## Case B · A local practical guide with no publishing treadmill

**Starting point:** A small fictional neighborhood group wants a public guide to recurring local questions and occasional updates. They do not want to maintain a social feed or moderate open comments.

**Concept path:** The primary relation is reader-service; community record is secondary. The reader promise is to keep selected reference pages organized and mark updates when the group has capacity. Anti-goals are daily posts and comments. Boundaries include consent for photos and no publication of private addresses or individual case details.

**Engineering implication:** Search for Blogger themes with legible static pages, a prominent maintained index, search, labels and mobile reading. A flashy magazine grid scores lower if it hides the guide's entry point. The concept may require a resource index page regardless of the selected theme. Document who can maintain it and how stale information will be marked.

**Completion state:** Purpose and navigation criteria are ready for candidate search; responsible editors and review cadence remain open.

## Case C · The beautiful result with an unusable license

**Starting point:** A public search returns three plausible XML themes for an independent fictional essay blog. Candidate Cedar has the closest look but no identifiable creator or current license. Candidate Ink has a clear license that prohibits modifications. Candidate Paper has a creator page, a clear license permitting the intended modifications, retained footer attribution, and readable Blogger XML, but its typography is less aligned.

**Decision path:** Cedar fails provenance/rights gate. Ink fails the required modification gate. Paper passes initial gates and enters the shortlist. The report explains its visual mismatch and proposes typography/color adjustments only if those changes remain within the license. Unknown accessibility behavior remains unknown until preview and QA.

**Engineering implication:** Preserve Paper's original file, license evidence, credit and hash. Inspect scripts and remote dependencies as text; do not import it to the live blog as a first test. Adapt only after the user selects it.

**Completion state:** Paper is an eligible candidate, not yet authorized or installed. The user's preference between its character and other lawful options is still required.

## Case D · A fit mismatch is not an excuse to invent a theme

**Starting point:** A fictional visual research journal needs both long essays and a curated series index. Search returns a traditional photo grid, a text-oriented archive theme and a multi-column magazine theme.

**Decision path:** The photo grid is visually close but makes long essays hard to enter. The magazine theme supports many widgets but adds trackers and dependencies the user rejects. The text-oriented archive supports long reading and labels; its landing page can be adapted into a series index without changing its XML widget model.

**Engineering implication:** Choose the closest lawful donor, preserve its credits, then adapt its front door and design tokens. The image-led reference can inspire spacing and color without copying assets or code.

**Completion state:** A candidate-specific plan exists. Build a minimal reversible patch, then validate series, archive, post, mobile and keyboard routes.

## Case E · Purpose stays unresolved, so construction pauses

**Starting point:** Someone says they want a personal blog, a portfolio, a space for public essays and a possible business, all at once, and is unsure which should lead.

**Decision path:** Keep those as competing hypotheses. Ask which work must be possible first and which exposure or maintenance burdens feel unacceptable. Offer alternative purpose statements and consequences. Do not select a template until the person chooses a primary relation or explicitly wants a broad exploratory homepage.

**Engineering implication:** No search result is useful until the requirements can distinguish candidates. The correct handoff may be a provisional brief and a pause.

**Completion state:** Concept discovery is explicitly unresolved. No artificial closure, selected theme or publishing promise is claimed.

## Structured artifacts

- [`blog-concept-brief.schema.json`](../schemas/blog-concept-brief.schema.json) defines a private, revisable concept brief.
- [`template-assessment.schema.json`](../schemas/template-assessment.schema.json) defines a private candidate record with provenance, rights, technical gates, unknowns and fit.

Do not use synthetic cases as proof that a real template is safe, licensed or compatible.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
