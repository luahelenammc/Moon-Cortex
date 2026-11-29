<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Backup, restoration and rollback

A rollback plan is not a sentence saying “restore the backup.” It is a known artifact, an authorized control path, a defined restoration scope and a verification procedure. Blogger stores theme and content as different artifact classes; the recovery plan must preserve that distinction.

## 1. Choose the correct backup

| Intended change | Required baseline | Recovery source |
|---|---|---|
| Theme XML, layout, CSS or scripts | Fresh Blogger theme backup XML | Immediately preceding theme export |
| One or more post bodies | Current body HTML per post plus content archive when available | Per-post body snapshot and authorized editor/API route |
| Content import/migration | Full content export and target inventory | Original Takeout/Blogger content archive |
| Widget settings/layout | Theme export plus current Layout inventory | Theme restore and, if necessary, manual widget configuration |
| Public visual redesign | Theme export, screenshots and route inventory | Theme restore followed by route QA |
| Domain, permissions or account settings | Owner's documented current settings | Official owner-operated settings; theme backup is insufficient |

A theme export cannot reconstruct deleted post text. A content archive cannot restore the current theme. A screenshot is not a rollback artifact.

## 2. Before-write backup gate

Before a production theme write:
1. confirm the exact blog and owner-authorized target;
2. use Blogger's current Theme backup control to download the theme;
3. preserve the exact downloaded bytes;
4. calculate SHA-256 and record size and timestamp;
5. copy the backup outside the only working directory;
6. open and parse the backup locally;
7. confirm the candidate patch has a reverse diff;
8. verify the owner can reach the official restore control;
9. check for concurrent edits since the inspected baseline.

Before a post-body write, preserve the exact current body and relevant metadata for every post in scope. A theme backup is not sufficient. For bulk migration, create a complete per-post inventory before the first write.

## 3. Backup naming and storage

Use a neutral name that identifies the artifact type and date without exposing private content. A private ledger may include the blog locator and post IDs. Keep the public repository free of real backups, raw posts, screenshots that expose private content, account identifiers and secrets.

Maintain separate folders or manifest sections for:
- original official exports;
- working copies;
- candidate patches;
- last known-good accepted versions;
- post-body snapshots;
- execution and verification records.

Never overwrite the only original backup with a candidate or post-save export. A backup that was not tested for readability is not yet a dependable recovery artifact.

## 4. Restoration procedure

For a theme regression:
1. stop further edits;
2. capture the current failed state and error privately;
3. select the exact last known-good theme backup;
4. confirm that the backup belongs to the same blog and predates the failed mutation;
5. restore it through the official Blogger Theme restoration route;
6. observe the actual confirmation;
7. export the restored theme again;
8. compare structural invariants and digest;
9. inspect index, permalink and affected widgets;
10. record whether restoration is verified or only attempted.

For a post-body regression, restore only the affected post's original body through its editor or a supported authorized content operation. Recheck title, URL, date, labels, status, media, embeds and comments. Do not delete and recreate the post as a shortcut.

## 5. Rollback scope

A rollback should reverse the mutation that caused the regression without erasing unrelated work. If another editor changed the theme after the baseline, restoring the old full theme may discard their changes. Reconcile the live state first and decide whether a bounded reverse patch is safer than whole-theme restore.

A rollback record should state:
- the regression and trigger;
- the last known-good artifact and digest;
- the artifact actually restored;
- the UI/API action used;
- whether the platform confirmed the operation;
- readback comparison;
- route and content checks;
- any changes that were intentionally retained;
- remaining uncertainty.

## 6. Import is not restoration of every layer

Blogger's content import accepts a Takeout feed.atom or a Blogger XML content backup. The import UI exposes an automatic-publication option. This operation is not the same as restoring the theme. It can create content records and affect publication state.

Never use a full content import to repair typography, colors, buttons or template markup. For a migration, preview the target, identify duplicates and publication behavior, confirm the auto-publish setting and maintain an import ledger. If those details are not clear, stop before importing.

## 7. Recovery acceptance

A recovery is accepted only when:
- the correct artifact was restored;
- the saved source was reopened/exported;
- the relevant structural invariants match the intended baseline;
- the affected routes render correctly;
- the content and metadata within scope remain intact;
- no unrelated concurrent edits were lost;
- the remaining differences are understood.

If the restore operation is confirmed but readback or rendering has not been checked, label it restored-but-unverified. Do not report “back to normal” from a success toast alone.


<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source).
