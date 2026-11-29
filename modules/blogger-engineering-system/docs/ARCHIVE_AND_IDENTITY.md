<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Archive and identity

Blogger exposes distinct artifacts. Keep their authority separate.

| Artifact | Represents | Does not establish |
|---|---|---|
| Official Theme backup | Current theme structure, styles, expressions and settings represented by export | Content archive or actual browser behavior |
| Google Takeout Blogger content export (often feed.atom) | Exported posts/pages/comments and metadata | Latest live theme or current state |
| Takeout layout, settings and media | Additional components, inventoried separately | Complete media ownership or tested restoration |
| Public Atom/RSS and DOM | Publicly observable content and behavior | Drafts, complete history or edit rights |
| Individual editor HTML | Current body for a specified post | Theme or permission to edit others |

Verify administrative identity, public domain, target post/page, role, count/status and timestamp. Google login on one surface is not proof of Blogger administration elsewhere. Public feeds can be paginated, shortened or disabled; reconcile by IDs, types and publication state. Distinguish media references from downloaded assets; do not assume every image in a multi-blog export belongs to target.

## Baseline

Record privately: timestamp, retrieval path, exact file size, SHA-256, theme family if established, blog identity, post/page counts by state, URL, representative sentinels and permissions. Hash exact bytes; preserve originals and immediately preceding rollback separately from historical archive. Test ZIP integrity and XML parsing locally; never extract paths outside a controlled directory. Do not publish exports.

Follow current official help for content backup/import. Documented Takeout import uses feed.atom from the target directory when available; older Blogger XML backups may also be supported. Import only for authorized recovery/migration, not styling. Review automatic publication and duplication risks. Restore theme separately through official theme controls. Verify restored export and public routes; do not claim exact media recovery if untested.

Latest authenticated export and current DOM govern editing. Design specs govern intent, not deployment facts. Prior candidates/hashes/notes are historical. Superseded variants are not rollback for later writes. Keep a private ledger of before, candidate, after, state and evidence. See [references](REFERENCES.md).
