<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# QA and regression contract

QA must answer two separate questions: did the intended change occur, and did protected behavior remain intact? A syntactically valid file or a successful save can answer neither question completely.

## 1. Evidence states

Use explicit evidence labels:

| State | Meaning |
|---|---|
| not_run | The check was not performed |
| blocked | The check could not be performed for a known reason |
| static_pass | Local parse/lint/structural check passed |
| preview_observed | A preview surface actually rendered and was inspected |
| applied | A production write was confirmed by the available surface |
| readback_verified | The saved/exported source was reopened and compared |
| rendered_sample_verified | The specified live routes and sample records were inspected |
| accepted | All required gates for the declared scope passed |
| rolled_back | A rollback was performed and its state was verified |
| applied_unverified | A write likely or definitely occurred, but readback is incomplete |

Do not use a higher state than the evidence supports.

## 2. Gate 0: identity and authority

Confirm the exact blog, account context, target artifact, owner authorization and allowed mutations. The current user request governs the scope, but access to a browser or connector does not automatically authorize every operation.

A theme-only task does not authorize post rewriting. A typography change does not authorize publishing drafts, deleting widgets, changing domains, altering analytics or editing comments. When the request is broad, define the scope through the minimum necessary clarification.

## 3. Gate 1: baseline and recovery

Require a fresh theme backup before a theme write and per-post body snapshots before content migration. Record source, time, size, digest and retrieval route. Verify the backup can be opened. Preserve the candidate and reverse patch. Reconcile concurrent changes before applying the patch.

If the owner cannot restore the artifact or the baseline is incomplete, identify that as a material risk. Do not claim a rollback path is tested when it has not been exercised.

## 4. Gate 2: candidate validation

For theme XML:
- complete document parses as well-formed XML;
- namespaces remain bound;
- no DTD/entity declaration is introduced;
- section and widget IDs remain stable unless explicitly authorized;
- widget type/settings and includable topology are reviewed;
- include targets resolve within their widget;
- data expressions and page branches remain present;
- CSS and JavaScript syntax are checked where tooling exists;
- external scripts/resources are inventoried;
- candidate diff is bounded and reviewable.

For post HTML:
- body fragment remains structurally coherent;
- no unauthorized title, URL, date, label or status change;
- media, links, captions, lists, quotes and custom embeds remain;
- changed paragraph classifications are justified;
- no content is silently removed by whitespace normalization.

Static validation is necessary but not sufficient. Blogger may apply platform-specific constraints beyond generic XML well-formedness.

## 5. Gate 3: preview and deployment decision

Inspect the actual preview if available. A screenshot of a public page is not the Blogger preview. If preview is unavailable, record the reason and keep the state blocked or candidate-only by default.

A production write without preview requires explicit acceptance of that specific risk, a fresh backup and a rollback path. Do not treat a generic user instruction to “finish everything” as evidence that a technical risk has been evaluated when the preview is unavailable and the deployment consequences are unknown.

## 6. Gate 4: apply and readback

After a save:
1. observe the actual success or error state;
2. reopen the editor or export the saved theme;
3. compare the saved source with the intended candidate;
4. explain serialization/normalization differences;
5. verify that the target artifact is the one changed;
6. check for concurrent edits and unexpected collateral changes.

A success toast confirms that the UI reported an operation. It does not prove that the correct blog, file, post or route was changed.

## 7. Gate 5: rendered route matrix

Test only the routes relevant to the task, but name them explicitly. Typical route classes are:
- home/index;
- paginated index;
- archive;
- label/search;
- individual permalink;
- static page;
- mobile-specific rendering.

For each route, inspect:
- title, date and metadata;
- body typography and paragraph rhythm;
- preview/excerpt behavior;
- images, captions, tables and embeds;
- links and visited/focus states;
- article accents and global navigation;
- buttons and animations;
- console errors and failed resources;
- horizontal overflow, reflow and keyboard use.

If the change affects one route only, state that other routes were not in scope or not tested.

## 8. Viewport and accessibility matrix

Where browser tooling permits, use representative widths such as 320, 390, 768, 1024 and 1440 CSS pixels. These are useful test points, not a substitute for full responsive testing. Also inspect browser zoom, keyboard navigation, visible focus, contrast, text reflow and reduced-motion preferences.

For visual QA, record viewport size and zoom. A screenshot without dimensions is incomplete evidence for a responsive defect.

## 9. Content migration coverage

For a request covering multiple posts, maintain a complete ledger:
- requested count;
- discovered count;
- inspected count;
- candidate count;
- changed count;
- saved count;
- readback-verified count;
- rendered-verified count;
- reviewed-no-change count;
- blocked/skipped count.

Every requested record must be accounted for. A sampled inspection cannot support a claim of exhaustive post migration. For editorial cohesion, every short-paragraph candidate must be classified and either changed or explicitly retained with a reason.

## 10. Regression severity

| Severity | Example | Response |
|---|---|---|
| Critical | Content loss, wrong blog changed, broken theme or publication state changed without authorization | Stop, preserve evidence, rollback |
| High | Widget disappears, route becomes unusable, links or media lost | Stop further writes; repair or rollback |
| Medium | Index/permalink inconsistency, date/title mismatch, broken button or unreadable highlight | Fix within bounded scope and rerun matrix |
| Low | Minor spacing or decorative inconsistency with no functional effect | Record and prioritize with owner |

Severity should reflect reader impact and recoverability, not how easy the fix is.

## 11. Final acceptance receipt

Return the exact scope; baseline and digest; change summary; requested and inspected counts; routes and viewports tested; static checks; preview state; apply confirmation; readback result; protected invariants; unresolved gaps; rollback artifact; and final disposition.

The phrase “all posts were updated” requires a complete per-post inventory, write receipts and readback for every requested post. The phrase “theme is verified” requires the saved theme and relevant rendered routes to have been inspected. Never substitute a test count for evidence of user-visible behavior.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
