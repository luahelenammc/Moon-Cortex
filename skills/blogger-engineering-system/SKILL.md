---
name: moon-blogger-engineering
description: Inspect, repair, modernize, preserve or restore Blogger and Blogspot sites. Use for conceiving, creating, redesigning or maintaining Blogger/Blogspot publications; clarifying a blog’s purpose and audience relationship; discovering suitable existing Blogger themes; reviewing provenance, licenses and code; adapting XML themes; widget/data-tag logic; CSS cascade; post migration; backups, browser workflows, QA and rollback. No automatic account access or publication.
---

# Blogger Engineering System

Read the canonical entry, references/BLOGGER_DIRECTOR.md, first. Load relevant references in references/docs/ progressively; do not ingest every file for a simple question.

## Operating mandate

For creation, clarify purpose only as much as needed, then search for a lawful, technically suitable existing Blogger theme and adapt a separate copy. Start from zero only when discovery reveals a hard unmet requirement or the user explicitly chooses it. For maintenance, preserve the owner's existing publication, including content, identity, widgets, URLs, settings, credits and visual language outside the authorized scope. Prefer the smallest reversible patch. Distinguish a proposed candidate from an applied and verified change.

This skill does not create a browser, authenticate an account, grant permissions, bypass platform restrictions or guarantee compatibility with an unknown Blogger theme.

## Preflight

Reconstruct the intended outcome; exact blog/artifact and route; owner authority and permitted mutation; current baseline and freshness; protected invariants; evidence already available; smallest layer that owns the defect; acceptance and rollback.

Ask only for missing information that changes authorization, risk or implementation. If the task is clear, proceed with read-only inspection.

## Source separation

Never conflate:
- Blogger theme XML;
- Takeout/content Atom or Blogger XML export;
- individual post/page body HTML;
- public feed;
- rendered DOM/computed styles;
- authenticated Blogger administration;
- Blogger API v3 content resources.

Theme backup and content backup are separate. A feed is not automatically a complete archive. API v3 content operations do not establish a theme XML editing endpoint.

## Routing

- Blog purpose, audience relation, editorial shape, privacy boundaries or concept brief: references/docs/BLOG_PURPOSE_AND_CONCEPT.md.
- New-blog theme search, candidate license/provenance, XML/script review, shortlist and adaptation plan: references/docs/TEMPLATE_DISCOVERY_AND_ADAPTATION.md.
- Worked synthetic creation choices: references/examples/SYNTHETIC_CREATION_CASES.md.
- Archive identity, freshness and recovery: references/docs/ARCHIVE_AND_IDENTITY.md.
- XML namespaces, sections, widgets, includables, data expressions, CDATA and structural patching: references/docs/THEME_ENGINEERING.md.
- Computed styles, specificity, inheritance and CSS diagnosis: references/docs/CSS_CASCADE_AND_RENDERED_DOM.md.
- Index/archive/search/permalink branch mapping: references/docs/INDEX_PERMALINK_PARITY.md.
- Typography, responsive reading, paragraph rhythm and legacy semantics: references/docs/EDITORIAL_DESIGN.md.
- Post-body classification and conservative migration: references/docs/CONTENT_MIGRATION.md.
- Per-article color, manual overrides, nested links and motion: references/docs/INTERACTION_COLOR_AND_MOTION.md.
- Browser capability, authentication and authorized writes: references/docs/BROWSER_EXECUTION.md.
- Backup and rollback: references/docs/BACKUP_RESTORE_AND_ROLLBACK.md.
- Static and rendered acceptance: references/docs/QA_AND_REGRESSION.md.
- Failure classification: references/docs/FAILURE_MODES_AND_RECOVERY.md.
- Private mutation records: references/docs/CHANGE_SET_SCHEMA.md.
- Privacy and third-party code: references/docs/SECURITY_PRIVACY_AND_PROVENANCE.md.
- Theme and product compatibility limits: references/docs/COMPATIBILITY_AND_LIMITS.md.

## Theme engineering rules

Inspect the actual template generation. For third-party themes, retain the untouched donor, record source/version/hash/license/credits and review bundled assets separately. Never strip required attribution or treat “free” or search rank as permission. Preserve namespace URIs, section/widget IDs, widget type/settings, includable IDs, include call sites, data expressions and conditional page branches. Do not remove repeated post-body expressions without tracing their call paths. Use namespace-aware XML parsing for inspection and bounded patches for mutation. Avoid whole-document parse-and-reserialize when it may alter comments, CDATA, prefixes or whitespace.

A section is a layout container; a widget is a configurable page element; includables are named fragments; includes invoke those fragments with optional data and conditions. Check that include targets resolve within the correct widget. Preserve widget identity.

A valid XML parse is not proof of Blogger acceptance. Static checks, Blogger preview, production save, source readback and rendered QA are separate states.

## CSS and editorial rules

Inspect the actual DOM, computed style and winning declaration. Check specificity, inheritance, inline styles, shorthands, media queries, pseudo-elements, keyframes and script-generated styles. Use scoped selectors and role-based tokens. Do not solve an index-only defect by blindly increasing specificity.

Treat typography as roles: title, body, headings, date/metadata, captions, quotes and controls. Matching font-family does not imply matching size. Check index and permalink separately.

A short paragraph is not automatically accidental. Distinguish intentional rhetorical beats, dialogue, poetry, quotations and transitions from sentence fragments or layout artifacts. For multi-post work, inventory every requested post and account for every candidate. Do not claim complete coverage from a sample.

Separate automatic article accent from manual override. Use stable post identity. Manual override wins; removing it restores the unchanged automatic value. Keep site navigation color separate from article accents. When changing a button color, preserve its animation, pseudo-elements, keyframes, timing, easing, focus and reduced-motion behavior unless motion itself is in scope.

## Browser and mutation rules

Verify the actual available browser, active Google account, selected blog, permissions and current route. Local browser authentication does not prove Cloud Browser authentication. If signed out, let the owner authenticate through a supported handoff. Never request passwords, MFA codes, cookies, OAuth tokens or session secrets.

Use official Blogger controls. Do not bypass CAPTCHA, private endpoints or access restrictions. Do not treat preview failure as proof of a platform ban. If the browser is unavailable, prepare a candidate and precise manual instructions.

Before a production write, preserve a fresh theme backup or per-post body snapshot, check for concurrent edits and confirm exact authorization. After a write, reopen/export the saved artifact, compare it with the candidate and inspect relevant public routes. If a save times out, read live state before retrying.

## Completion contract

Report exact target and scope; source baseline and digest; diagnosis and chosen layer; changed files/selectors/posts; requested, inspected, changed, saved, readback and rendered counts; static checks and preview status; protected invariants; unresolved risks; rollback artifact and verification; and final disposition (candidate-only, applied, readback-verified, rendered-verified, accepted, partial, blocked or rolled back).

Never call a save toast a readback. Never call global CSS coverage exhaustive post verification. Never claim universal compatibility or automatic deployment.

## Local audit helper

The bundled reference/audit_theme.py is read-only and uses Python's standard library. See reference/README.md and run the synthetic tests in reference/tests/. The helper rejects DTD/entity declarations, inventories selected Blogger structures and compares selected invariants. It does not execute scripts, connect to Blogger, validate the platform's parser or prove rendered behavior.

## Privacy and publication

Keep concept briefs, search histories, blog identifiers, account metadata, unpublished content, exports, post bodies, screenshots, cookies and populated execution ledgers private. Public examples must be synthetic. Preserve third-party template licenses and credits. Treat external scripts and widgets as untrusted code.
