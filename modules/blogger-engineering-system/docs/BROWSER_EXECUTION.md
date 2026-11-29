<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Browser execution, authentication and authorized mutation

This document governs the browser adapter boundary. It describes how an agent should use a real available browser surface or hand work back to the owner. It does not grant access, create a session, bypass platform controls or imply that every ChatGPT session exposes Cloud Browser.

## 1. Verify the actual surface

Before a browser action, establish which browser surface is available (Cloud Browser, supported computer-use tool, API client or human-operated browser); whether the current session is authenticated; which Google account is active; which Blogger blog is selected; which permissions are visible; whether the intended editor/control is present; and whether the browser is on the expected domain and route.

A local desktop login does not prove that a separate cloud browser shares cookies or credentials. A prior successful browser session does not prove the current session remains authenticated. Do not infer administrative access from a public blog page.

## 2. Human authentication boundary

If the browser is signed out, the owner should authenticate through the supported handoff/control surface. Never ask the user to paste a password, MFA code, session cookie, OAuth token or recovery code into the conversation. Do not attempt to extract or replay browser storage. Do not automate around CAPTCHA, identity checks, rate limits or access restrictions.

If the current runtime cannot hand control to the owner, stop at the authentication boundary and provide a manual route. Do not claim that the Blogger platform blocks all AI agents because one session could not authenticate.

## 3. Supported Blogger surfaces

The official Blogger Help documentation describes Theme → More → Edit HTML for theme HTML/XML edits; Theme → Customize for supported visual settings and custom CSS; Layout for adding or configuring gadgets/widgets; Theme → Backup for downloading a theme copy; and Theme → Restore for uploading a theme file.

Exact labels and layout can change by locale or product update. Recheck the current UI rather than relying on a remembered screenshot. Use the official UI path and observe the actual confirmation/error.

The Blogger API v3 documents resources and operations for posts, pages, comments and related content. It must not be presented as a theme XML editor. An API write to a post requires the correct resource, blog/post identifiers, OAuth scope and owner authorization. API capability and browser capability are separate.

## 4. Read-only first

A safe browser session begins with read-only inspection: confirm the blog; inspect the current theme or post; capture the current state privately; compare it with the local baseline; confirm no unexpected concurrent edits; identify the exact control that would perform the write; and stop if the UI or target differs from the plan.

Do not click Save, Publish, Delete, Restore, Import or similar controls during reconnaissance unless the owner has authorized that specific mutation.

## 5. Apply through official controls

For a theme change, prepare a complete candidate XML and use the supported restore/upload route where appropriate, or use Edit HTML for a bounded source edit. Do not paste a truncated fragment into the theme editor and assume the rest remains intact.

For a post change, open the exact existing post and use the HTML editor. Confirm the title and permalink before saving. Do not create a replacement post or alter publication status unless separately authorized.

For content import, inspect the auto-publish option and exact import target. Importing an Atom or content XML archive can create or publish many records. It is not a safe substitute for a theme edit.

## 6. Failure classification

| Observation | Classification | Safe next step |
|---|---|---|
| No browser tool is available | Runtime capability gap | Prepare candidate and manual steps |
| Browser opens public blog but is signed out | Authentication gap | Owner signs in through supported handoff |
| Wrong Google account or wrong blog selected | Target identity failure | Stop writes and resolve identity |
| Permission denied | Authorization failure | Obtain proper owner/role authorization |
| Preview iframe or embedded page fails | Preview failure; cause unknown | Record exact error; continue static work |
| Theme upload rejects XML | Platform/parser acceptance failure | Inspect exact message and template invariants |
| Save times out | Write outcome unknown | Read live state before retry |
| Save confirms but page looks unchanged | Readback/rendering mismatch | Inspect export, cache, route branch and computed styles |
| Public page works but admin editor is unavailable | Read-only public visibility | Do not infer admin rights |

A preview failure is not proof of an anti-agent policy. A successful public page load is not proof of write access. A timeout is not proof that a save failed.

## 7. When preview is unavailable

If preview cannot be used, finish static XML checks; compare structural invariants; inspect the public DOM where permitted; prepare a candidate file and diff; state exactly which runtime checks remain unperformed; offer manual owner-side preview steps; and do not deploy merely because static checks pass.

A bounded production write despite missing preview requires explicit acceptance of that specific risk, a fresh backup and a documented rollback. The default is to stop before the write when the deployment risk cannot be responsibly evaluated.

## 8. Readback after save

After the UI confirms a write, reopen or re-export the theme/post; compare the actual saved artifact with the intended candidate; explain any Blogger serialization or normalization differences; inspect the relevant public routes; test visible controls and links; record the exact routes and viewport sizes checked; and preserve the new known-good backup.

If the browser session ends after the save but before readback, the state is applied-but-unverified. Do not claim accepted completion.

## 9. Manual handoff format

When execution cannot continue, provide exact target surface and expected account/blog; current authentication state; file to upload or exact bounded patch; UI route and action sequence; expected confirmation; pre-write backup and rollback; checks the owner should perform after saving; and what remains unverified.

A useful handoff makes the next human action small and safe. It must not ask the owner to repeat research that has already been completed.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
