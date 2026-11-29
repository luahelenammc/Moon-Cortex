<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Source model, identity and archive integrity

Blogger maintenance fails early when several distinct artifacts are treated as interchangeable. The first engineering task is not changing code; it is establishing what each file represents, how complete it is, who controls it and whether it is current.

## 1. Artifact classes and authority

| Artifact | What it can establish | What it cannot establish alone |
|---|---|---|
| Blogger theme backup XML | A serialized theme/template state at the time of export | Posts, pages, comments, current rendered output or later edits |
| Google Takeout Blogger export | Content records represented by the exported blog archive | Current theme, complete live rendering or account access |
| Takeout feed.atom | Atom feed entries included in that export | That a public feed or partial export represents all live or historical records |
| Blogger's own post/page XML backup | Content backup that Blogger documents as importable | Theme state or proof of exact restoration |
| Individual post editor HTML | Current stored body for one identified post | Global theme, other posts or publication rights |
| Public permalink | What a public route currently renders | Drafts, private pages, hidden settings or the full archive |
| Public Atom/RSS endpoint | Items exposed by the configured feed | Completeness, all comments, drafts or admin-only state |
| Rendered DOM and computed styles | Actual browser output for a route and viewport | Source ownership, unpublished content or behavior on untested routes |
| Screenshot | A visible state at a time and viewport | DOM semantics, computed cascade, hidden content or interaction states |

The source of truth depends on the question. For current theme structure, use the latest official theme export. For a post body, use that post's current editor state or a verified content export. For visible behavior, inspect the rendered page. For permissions and publication, inspect the authenticated administrative surface.

## 2. Blog identity and scope

Before a write, resolve the exact blog using the authenticated Blogger selector or an owner-supplied stable identifier. Confirm the displayed title, public URL/custom domain and administrative context. A familiar avatar, a browser tab title or a previously visited URL is not enough.

Maintain private identity metadata in the user's own ledger. Public documentation and synthetic fixtures must not include real blog IDs, owner email, account names, private post URLs, backup filenames or access tokens. A public URL can still reveal an unpublished relationship or sensitive author identity; publish it only when intentionally public and necessary.

A change set should distinguish the human-facing blog identity, the stable technical locator, the artifact identity and the rendered route. Do not infer one identity from another. If the current browser is signed into the wrong Google account or the blog is missing from the selector, stop before mutation.

## 3. Freshness and completeness

Every artifact inventory should record:
- retrieval timestamp and timezone;
- retrieval route and account context, where private;
- filename, byte size and SHA-256 for local files;
- export format and tool;
- blog identity and record categories represented;
- counts by record type and publication state, when the export actually exposes them;
- pagination, feed settings or known omissions;
- representative sentinel IDs or URLs stored privately;
- whether the artifact is original, transformed, extracted or normalized.

A public feed can be shorter than the archive because feed settings or endpoint behavior may limit the visible set. A count of feed entries is not a verified count of all posts. Likewise, a Takeout folder can contain multiple blogs, media, settings and records; do not assume every file belongs to the selected blog. Reconcile entries by stable identifiers and types, not title alone.

## 4. Theme backup and content backup are separate

Blogger documents two separate operations:
- use the Blogger Theme menu's Backup control to download a copy of the theme;
- use Google Takeout or the Blogger content backup route for posts, pages and comments.

A theme backup is the immediate rollback for template changes. A content archive is the recovery source for content. Keep them separate and label them accurately. A copy of the theme is not a full blog backup; a Takeout archive is not a current theme export.

For a content import, Blogger documents the Takeout Blogger folder and its feed.atom artifact, and also notes that Blogger's own XML content backup can be imported. The import UI includes an option to publish imported posts and pages automatically. A migration plan must explicitly review that setting before import. Never use content import to solve a CSS or layout problem.

## 5. Baseline and archive manifest

A private baseline manifest should include:

~~~json
{
  "artifact_type": "theme_xml",
  "retrieved_at": "2026-11-29T18:00:00-03:00",
  "source": "official_blogger_theme_backup",
  "file_name_private": "theme-backup.xml",
  "size_bytes": 0,
  "sha256": "replace-with-real-digest",
  "blog_locator_private": "replace-with-private-locator",
  "parser": "offline-read-only-xml-audit",
  "parse_state": "not_run",
  "concurrent_change_check": "not_run",
  "rollback_role": "pre-change-theme"
}
~~~

The values above are placeholders, not evidence. Never publish a manifest populated with a real user's private locator or backup digest unless disclosure is intentional and safe.

Preserve at least:
1. the latest official theme export before mutation;
2. the content archive when post-body migration is in scope;
3. the candidate patch or candidate XML;
4. the pre-change digest and post-change digest;
5. the last known-good export after accepted changes;
6. a concise execution ledger that identifies the exact mutation and evidence.

Store the baseline outside the only working copy. Verify the file opens, its digest is stable and the rollback path is known before changing production.

## 6. Reconciliation when sources disagree

When a public page, editor, feed and export disagree, classify the conflict:
- freshness conflict: one artifact is older;
- scope conflict: one source excludes drafts, pages or older entries;
- representation conflict: the export and rendered HTML serialize content differently;
- identity conflict: two records share a title but have different stable IDs;
- publication conflict: a draft or scheduled post is not public;
- concurrent-write conflict: another editor changed the artifact after the baseline.

Refresh the source that owns the disputed fact. If that is impossible, preserve the conflict and mark the proposed write blocked or conditional. Do not silently overwrite a newer state.

## 7. Restoration boundaries

Restore a theme through the official theme restoration control or another currently documented owner-operated path. Restore a post body through the corresponding post editor or a supported content API if available and authorized. Do not upload a content Atom export into the theme editor. Do not import a theme XML as content.

After restoration, export the restored artifact again and compare it with the intended baseline. Blogger may normalize or serialize content differently; byte inequality does not automatically prove semantic failure. Inspect widget identity, section structure, key expressions and rendered behavior. A successful restore toast is only an operation receipt until readback and route checks are complete.

## 8. Evidence labels

Use explicit states:
- **observed:** directly inspected on the live UI or rendered route;
- **exported:** present in an owner-provided or official export;
- **parsed:** successfully read by a local parser;
- **inferred:** a conclusion from available observations;
- **proposed:** a candidate change not applied;
- **applied:** a write operation was confirmed;
- **readback verified:** the current saved artifact was reopened/exported and matched the intended change;
- **rendered verified:** the relevant live route was inspected after the change;
- **unknown:** the available sources do not resolve the question.

Never upgrade a state merely because a later assistant repeated it. See [QA and Regression](QA_AND_REGRESSION.md).


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
