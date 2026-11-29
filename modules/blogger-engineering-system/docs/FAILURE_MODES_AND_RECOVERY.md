<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Failure modes and recovery

A failure should be classified from observed evidence before the agent chooses a response. Treating every failed browser action as a platform policy, every preview error as invalid XML, or every timeout as a failed save produces bad diagnoses and risky retries.

## 1. Failure taxonomy

| Failure family | Observable evidence | What it does not prove |
|---|---|---|
| Retrieval gap | Theme/export/feed cannot be obtained | That the artifact does not exist |
| Identity mismatch | Wrong blog/account or target missing from selector | That the user lacks ownership |
| Authentication gap | Sign-in page, expired session or challenge | A general Blogger prohibition on AI |
| Authorization gap | Explicit permission denial or unavailable control | That another authorized route is impossible |
| Runtime capability gap | Browser/API tool unavailable in this session | That the platform blocks all automation |
| Preview failure | Embedded frame error or preview route unavailable | That the XML is invalid or save is blocked |
| XML parse failure | Local parser reports malformed XML | That the platform itself rejected the file |
| Platform acceptance failure | Blogger save/restore returns a specific error | The exact cause beyond the message without further evidence |
| Cascade/rendering failure | Saved page differs from candidate | That the CSS declaration was never applied |
| Concurrent edit | Current export differs from baseline | That the other edit is incorrect |
| Unknown write outcome | Timeout or disconnected browser after save action | That the save failed |
| Coverage failure | Some requested posts/routes have no ledger entry | That the uninspected items are correct |

## 2. Triage sequence

1. Preserve the current observation, error message and time.
2. Confirm target identity and current session state.
3. Identify which operation failed: retrieve, parse, preview, apply, readback or render.
4. Reproduce once through the same legitimate route if safe.
5. Inspect current live state before retrying any potentially state-changing action.
6. Continue independent read-only work if it remains safe.
7. Choose a recovery path that does not bypass access controls or overwrite concurrent work.
8. Record what remains unknown.

Do not loop on the same failed action. A repeated identical attempt without new evidence is not progress.

## 3. Browser and authentication failures

If no browser tool is available, prepare the exact candidate and manual steps. If the browser is signed out, use a supported owner handoff. If the owner cannot take control in the current runtime, stop at that boundary.

A local Chrome session and a cloud browser session may have separate authentication state. Verify the actual session rather than inferring from another browser. Never request secrets or attempt to replay cookies. Do not claim that Blogger blocks all AI agents based on one unauthenticated session.

## 4. Preview failures

A preview can fail because of the embedded browser, a frame restriction, a transient network error, a script exception, a login state or a malformed template. Capture the exact visible error and check whether the public route and local XML parse behave differently.

When preview remains unavailable:
- finish static checks;
- inspect the public DOM where allowed;
- verify the candidate and rollback;
- label preview as blocked;
- do not claim runtime acceptance;
- require explicit risk acceptance before any bounded production deployment.

## 5. XML and Blogger acceptance failures

If the local parser fails, identify the exact line/column and inspect entity escaping, tag nesting, namespace bindings and CDATA terminators. Do not rewrite the entire document as a first response.

If local parsing succeeds but Blogger rejects the theme, capture the exact platform message. Inspect widget settings, IDs, required includables, unsupported attributes and platform-specific invariants. Some widget errors may relate to settings that cannot be repaired by changing CSS. Do not remove a widget merely to get the template to save.

## 6. Save timeout and ambiguous outcomes

A save timeout is a dangerous state because the write may have occurred. Do not click Save again or replay a bulk operation. Reopen the current editor or export the theme/post and inspect whether the candidate is already present. If the outcome remains unknown, preserve that uncertainty and avoid duplicate writes.

## 7. CSS and rendering failures

If the page looks unchanged:
- inspect whether the rule is present in the saved theme;
- confirm the selector matches the actual DOM;
- inspect specificity and winning declaration;
- check inline styles and generated classes;
- check route-specific markup;
- inspect media queries and cached resources;
- verify the relevant CSS file or font loaded.

If only the index fails, inspect preview branch and snippet transformation. If only the permalink fails, inspect the item branch and post body. Do not add broad !important rules without locating the cause.

## 8. Concurrent edits and stale baselines

If the live export differs from the inspected baseline, stop and diff. Separate the user's new changes from the current task. Rebase the candidate against the latest state and preserve unrelated edits. A full theme restore may erase legitimate work made after the backup.

## 9. Recovery and escalation

Rollback when a critical/high regression is confirmed and a known-good artifact exists. For a medium defect, repair with a bounded patch and rerun the affected matrix. For a low defect, record and prioritize. If the recovery path is not known or the write scope is unclear, stop before destructive action.

A final failure report must state the last confirmed action, the exact failure class, evidence, whether a write may have occurred, current live-state knowledge, safe next action and unresolved uncertainty.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
