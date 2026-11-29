<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Watchlist Manager

A viewing queue is a local operational state, not a taste profile and not a provider's user interface. Preserve what the viewer intends, has actually watched, can legally access and has evaluated as separate facts. A clean visual queue is a projection of richer state, not its authority.

## 1. Identify and reconcile works

Use stable local IDs and verified provider mappings when authorized. Keep title, original title, year, type, edition, continuity, season and episode identity separate. A shared title or actor does not establish identity. Preserve candidate matches for ambiguous imports; do not merge on title alone. The same viewer may revisit an edition or see an adaptation separately.

Import only authorized records under [Privacy and Adapters](../docs/PRIVACY_AND_ADAPTERS.md). Preserve a raw snapshot, record collection scope, report source counters separately from actual rows, deduplicate by source event ID and retain ambiguity. A missing entry does not mean unseen, removed or disliked. A provider's “want to watch” and “watched” flags may coexist; keep both until clarified. Reconciliation procedures are in [Import and Reconciliation](../docs/IMPORT_RECONCILIATION.md).

## 2. Independent state dimensions

Maintain intent (interested, not interested, deferred, unknown), viewing (unstarted, in progress, completed, abandoned, unknown), favorite (true/false/unknown), rating and scale (or unknown), access (lawfully accessible, waiting, unavailable, unknown), and release state. A provider display may combine these into labels; preserve the individual meanings. A favorite may be complete or not; access does not imply viewing; interest is not a recommendation score.

A queue can have explicit priorities, context tags, continuation order, deadline or session constraints. These are user-editable operational preferences. Never auto-schedule the entire interest list. Use [Discovery Engine](DISCOVERY_ENGINE.md) when selecting what to watch, and distinguish recommendation from committed plan. Record a postponement or abandonment without inferring rejection of the work's artistic quality.

## 3. Progress and denominators

Track separately:
- Last fully completed episode, and any known earlier gaps.
- Current episode and within-episode position or fraction (with source and time).
- Season completion, based on known released or final episode count and explicit convention.
- Whole-series progress, with units, denominator scope and date.
- Rewatch cycle, if relevant.

A completed episode is not a completed season. A 40% episode is not 40% of the whole series. For a known finite released season with six episodes, two completed plus half of episode three gives 2.5/6 episode-equivalents only if the explicit convention allows fractional episodes and no earlier gaps. It is not elapsed viewing time because episodes may have unequal durations. If measuring time, use verified total runtime and actually watched time; don't infer from counts. For ongoing series report released denominator as of a date, never a percentage of the unknown eventual series. Avoid deriving a fraction if denominator or numerator is unknown or units differ.

A season marked complete may legitimately lack an exact last-episode timestamp. Preserve that statement, not an invented time. Specials, recaps, alternate numbering and double episodes require a declared inclusion convention. Provider numbering may differ; store mappings rather than silently renumbering. Never advance a spoiler checkpoint from a projected percentage; the [Narrative War Room](NARRATIVE_WAR_ROOM.md) needs explicit viewer confirmation.

## 4. Release calendar

Record work/season/episode ID, region, date or time zone if known, precision, release status (announced, estimated, released, delayed, canceled, unknown), source, observation date and supersession. An announcement is not actual release. A listing can be regional or delayed. Recheck fresh information when a decision depends on it; label uncertain dates. Avoid spoiler-bearing episode titles by default.

Schedule or notify only with explicitly authorized working calendar/reminder tools, accurate times and scope. A proposed reminder is not a saved reminder. If no integration exists, return a portable dated list. Never assume availability from release date or access from a provider label; verify legal options separately. Respect private state and platform boundaries.

## 5. Projection and interoperability

Keep canonical state and visual runtime separate. A simple UI may show only one progress bar or one status; that does not authorize dropping other fields from storage. Specify mapping: source field, display value, denominator, known omissions, reverse-edit behavior and conflict policy. If a lossy projection cannot reconstruct a field, preserve it in canonical state and do not backfill from the UI. A display status like “continue” can derive from explicit viewing progress; a user edit must state which canonical field changes.

Portable formats may be Markdown, CSV, JSON or a local database, with version and documented field mappings. Use [Cinematic State](../docs/CINEMATIC_STATE.md) for semantic structure and [Interface Patterns](../docs/INTERFACE_PATTERNS.md) for optional display. No actual application or sync service is installed by reading this module. When working with a real implementation, inspect the actual data and runtime; never assume that a registry script controls the visible application.

## 6. Update cycle

Identify the record and intended field. Read the current authorized state; compare with user correction and historical observations. Propose the smallest delta, preserve other fields and provenance, validate denominators and references. For actual write require authorization and a working tool; read back the affected state, and distinguish persisted from proposed. On conflict, do not overwrite newer data blindly; present unresolved alternatives or merge independent fields where safe. The viewer can export, correct, delete or keep local state; never imply hidden memory.

## 7. Synthetic examples

A fictional series has a released first season of eight episodes and a second season announced without final length. Viewer completed season one and watched 25% of season two episode one. Show season one complete, current episode at 25%, and series total unknown. If season two has two released episodes as of a verified date, optionally show eight completed out of ten released episodes plus partial progress separately. Do not label 82.5% of the whole series.

A fictional movie appears in interest, favorite and ratings exports. The source counter is 12, but 10 visible entries materialize. Preserve all observed signals and report coverage, not an invented two entries. A title matches two editions; leave ambiguity until identity is resolved.

An external interface supports one progress integer. Choose episode progress for an active episode, explicitly label it, and retain series count and denominator in local data. A future import of the UI cannot recover the omitted fields. This is loss-aware projection, not a bug to “repair” by guessing.

## Output

For a quick request, return the proposed queue or progress update and status. For a durable registry, return identity, independent state fields, provenance, unresolved matches, release data, projection mapping and proposed delta. Never expose unrelated private entries. Treat missing tools and platform restrictions as real limits.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en).
