<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Cinematic State Contract

A local semantic contract for Markdown, JSON, CSV or database storage. No mandatory implementation, hosting or hidden memory. Schema version 0.2 describes meanings, not a migration service. The user owns state and may export, correct or discard it. A profile need not exist before using the module.

## Entities and authority

| Record | Required semantic fields |
|---|---|
| Work | local ID, title, original title if known, year/type, edition/continuity, optional provider mappings |
| Observation event | event ID, work ID, category, value, scale/units, event date or unknown, observed date, source, completeness |
| Feature claim | work/scene/arc scope, feature definition, observed value, provenance, evidence, confidence |
| Taste hypothesis | ID/revision, mechanism, direction, conditions, anchors/counteranchors, alternative, confidence, temporal layer, status |
| Session | desired experience, time/energy, hard limits, optional language/region, as-of |
| Forecast | ID, target/scale, work ID, conditions, band, confidence, evidence, made-at, resolution criterion and status |
| Outcome | separate event linked to forecast if applicable; actual report, scale, time and conditions |
| Viewing state | work/edition, intent/viewing/favorite/access, confirmed checkpoint, episode progress, series progress, as-of |
| Narrative case | case/continuity, horizon, claim ledger, graphs, orphans, models, predictions/falsifiers, revision events |
| Release observation | work/episode ID, region/date/time zone/precision, status, source and observation date |
| Import snapshot | source, scope, capture date, counter/row/unique/mapped counts, unknowns, raw local reference |
| Revision | ID, target, predecessor, reason, affected fields, source, date, proposed/persisted status |

Work identity is not a rating or opinion. Observation events remain distinct even when they share a work ID. Use explicit unknown values; absent fields do not imply false. Retain raw snapshots separately from interpreted state. A source counter and materialized list are separate observations. Current explicit viewer correction wins for current preference or progress; external facts require appropriate source evidence; the viewer's confirmed checkpoint governs spoiler authority. The schema itself owns no person's facts.

## Provenance and reconciliation

Record source type (viewer report, imported record, external metadata, permitted narrative evidence, analyst inference), reference, scope, observed date and collection limitations. A comment associated with an account is attributed evidence, not proof of sole human authorship. Do not infer exact timestamps from relative dates unless reference time and precision support it. Preserve rating scale; avoid merging ordinal scales silently. Duplicate source/event IDs require conflict review; repeated viewing and reviews are distinct events.

For imports use [Import and Reconciliation](IMPORT_RECONCILIATION.md). Report coverage and ambiguous mappings. For viewing progress record numerator, denominator, units, denominator scope, inclusion convention, as-of and source. A released-episode denominator is not eventual series size. A current episode fraction is separate from last completed episode. For forecasts preserve original record and actual outcome separately. For narrative, every claim and edge must have authorized horizon and epistemic label.

## Minimal synthetic portable example

The following JSON is illustrative, not an executable schema, real work or real profile. Fields are optional when not relevant; null means unknown, not false.

```json
{
  "schema_version": "0.2",
  "works": [{"id": "fiction-01", "title": "Cedar Station", "edition": "synthetic-original", "type": "film", "year": null}],
  "events": [
    {"id": "obs-01", "work_id": "fiction-01", "category": "rating", "value": 4, "scale": "1-5", "event_date": null, "observed_at": "2026-01-01", "source": "synthetic viewer report"},
    {"id": "obs-02", "work_id": "fiction-01", "category": "favorite", "value": false, "observed_at": "2026-01-01", "source": "synthetic viewer report"}
  ],
  "hypotheses": [{"id": "th-01", "revision": 1, "mechanism": "consequential dialogue", "condition": "reflective session", "anchors": ["obs-01"], "counteranchors": [], "confidence": "low", "layer": "emergent", "status": "provisional"}],
  "forecasts": [],
  "narrative_cases": [],
  "revisions": []
}
```

This example does not establish why the viewer rated the film; the mechanism remains low-confidence until a reason and contrast are supplied. A false favorite flag is explicit, not inferred from rating. No personal data is encoded.

## Delta and portability

A proposed update identifies target, old state, changed fields, new values, evidence, reason and expected conflict behavior. Avoid copying unrelated history into every response. Preserve historical observations, append corrections, and supersede interpretations rather than rewriting them. Current state can be exported as a minimal checkpoint with schema version and provenance; a projection may omit details but cannot become authoritative. Apply [Temporal Taste](TEMPORAL_TASTE.md) and [Interface Patterns](INTERFACE_PATTERNS.md).

Actual persistence requires explicit authorization, working tool, correct target and readback. On conflict inspect newer state; do not overwrite independent edits. If no storage exists, return a portable proposed delta and mark unsaved. No profile is shared with other modules unless the viewer chooses scope. No telemetry or automatic synchronization is implied.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en).
