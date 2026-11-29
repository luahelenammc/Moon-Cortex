<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Cinematic State Contract

A local state may be a short Markdown note, JSON/CSV files or a database; this is a semantic contract, not a mandatory executable schema.

| Record | Minimal meaning |
|---|---|
| Work | local ID, title, original title, year, type, edition/continuity, optional provider IDs and permitted URLs |
| Observation event | event ID, work ID, type (rating/favorite/viewing/comment/intent/rewatch/correction), value, scale, observed date, source, completeness |
| Taste hypothesis | dimension, direction, condition, positive/negative anchors, alternative explanation, confidence, review date, status |
| Session | desired experience, time, energy, hard limits, optional access region |
| Forecast | work ID, target, band/scale, confidence, evidence, date, conditions, actual outcome separately |
| Viewing state | work ID, viewing/intent/favorite status, viewer-confirmed checkpoint, separate episode/series progress, as-of date |
| Narrative case | version, horizon, evidence, claims, open questions, predictions/falsifiers, revision events |
| Release observation | work/episode ID, date, region, release status, source, observed date |

Tri-state true/false/unknown: absent is unknown. Preserve raw snapshots separately from inference. Keep multiple events per work, deduplicate by source/event ID. Retain ambiguous matches. Source counters and materialized records are separate observations; report discrepancy, never invent repair. Preserve rating scale and distinguish observation date from watch date; anchor relative dates.

Current explicit correction wins for current preference or progress; historical records remain historical. External metadata owns verified external facts only; local case checkpoint owns spoiler authority. Schema owns no person's facts.

On import report counts by source/category, duplicates, unresolved matches, missing fields and coverage. Refresh relevant evidence rather than re-ingesting everything. Propose a minimal state delta, persist only with authorization and readback, export a user-owned profile only by choice. No hidden telemetry.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en).
