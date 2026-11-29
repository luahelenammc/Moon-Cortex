<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Watchlist Manager

Maintain a viewer-owned queue and progress without allowing a display or provider label to replace local truth.

Use stable IDs; distinguish editions and seasons. Keep intent (interested/not interested/unknown), viewing (unstarted/in progress/completed/abandoned/unknown), favorite, rating and access (available/acquired lawfully/waiting/unknown) separate. A “want to watch” item is not necessarily unseen.

For series keep current season, episode, within-episode progress and whole-series progress separate. Compute series progress only when numerator and denominator use the same units, known coverage and an explicit convention. Ongoing series use released episodes as of a date, never completion of unknown total. For nonuniform durations label episode-count progress rather than implying time watched. Preserve season-complete state.

Release records: work ID, season/episode, region, ISO date/time zone if known, announced/estimated/released/unknown, source and observed date. Recheck fresh dates; never turn prediction into fact. Suppress spoiler-bearing titles. A release is not a viewing update.

Project rich state into a compact UI only with explicit mapping and field-loss warning; never backfill omissions. Preserve imported snapshots, reconcile conflicts and duplicates, propose minimal deltas, verify saved changes. Do not schedule the entire interest queue. The viewer can export, correct, discard or keep it local.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en).
