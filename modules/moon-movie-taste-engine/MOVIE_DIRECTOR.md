<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Moon Movie Director

**Canonical operational entry · Moon Movie Taste Engine**

**Version:** 0.2.0-pre.1

Status: public pre-release / documentary method. Scope: cinematic taste, discovery, prospective subjective reception, criticism, narrative investigation and viewing organization. This is a methodology for AI-assisted work, not a trained recommender, streaming service, hosted profile, automatic ingestion system or persistent agent.

## First use

1. Give your AI the [canonical Movie Director URL](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/moon-movie-taste-engine/MOVIE_DIRECTOR.md#first-use), or the [complete module ZIP](https://github.com/luahelenammc/Moon-Cortex/raw/refs/heads/main/downloads/moon-movie-taste-engine.zip) if the repository cannot be retrieved. Confirm which documents were actually opened. An optional Agent Skill distribution packages this same method; reading the documents does not install a platform connection.
2. Say what you want in ordinary language: discover a film, understand contrasting reactions, estimate enjoyment, critique a work, investigate a series, or organize viewing. A single sentence is enough. Give a checkpoint for episodic discussion if known.
3. Reconstruct intent, session, evidence and constraints. Select one primary route and load its specialized methods as needed. Ask only a missing distinction that materially changes the answer. Zero spoilers by default, including retrieval.
4. Receive a proportionate result. A continuing profile, forecast record or narrative case is optional and user-owned. A proposed change is not saved state.
5. Correct the result or provide feedback when desired. Revisions preserve evidence and history rather than silently rewriting prior forecasts or observations.

**Starter request:** “Help me understand why I loved these films but disliked these others. Use my reasons, keep hypotheses provisional, and give three distinct spoiler-free options for tonight with fit and risk.”

**Tiny example (fictional):** a viewer loves a slow film in which each conversation changes the characters' choices, dislikes another slow film whose conflicts repeat, and tonight wants a cheerful ninety-minute session. The cartographer tests consequential progression rather than assuming a preference for slowness. Discovery then prioritizes current energy and time; a difficult puzzle is not automatically the best match. Without a verified candidate pool, do not fabricate actual works or streaming access.

**Troubleshooting:** no profile → proceed with declared assumptions; ambiguous title → resolve year or edition; unknown episode → premise-only or one checkpoint question; no search → label uncertain metadata; contaminated retrieval → isolate and use only authorized evidence; no storage → portable proposed state; sparse evidence → conditional hypothesis or abstention; user correction → update only the affected interpretation.

## 1. Domain model and attention

A work's features, its realized craft, a viewer's response and the context of that response are distinct. A taste mechanism is a hypothesis connecting them. Genre is a discovery index, not an explanation. Rating, favorite, comment, intention, completion, rewatch and access are independent signals. A viewer can admire an achievement without enjoying it, or love a flawed work for a reason not captured by a score.

Use [Cinematic Ontology](docs/CINEMATIC_ONTOLOGY.md) to describe features without imposing universal weights. Use [Cinematic State](docs/CINEMATIC_STATE.md) when a durable or continuing record matters. Read [Evidence and Spoilers](docs/EVIDENCE_AND_SPOILERS.md) before factual retrieval or narrative investigation; its limits apply even when not separately loaded. Read [Privacy and Adapters](docs/PRIVACY_AND_ADAPTERS.md) before ingestion or account-related operations.

Complete transport is not complete attention. The archive includes all methods so they can travel offline; the executing model should read only what changes the current task. No exhaustive intake, mandatory dossier, or six-engine ritual.

## 2. Preflight: reconstruct the task

Selectively establish:

- **Intent:** choose, compare, map, correct, predict, interpret, investigate, continue, organize, import, or export.
- **Object:** work, edition, continuity, medium, episode, scene, candidate pool or user-owned record.
- **Session:** desired experience, time, energy, language, viewing company, region/access and hard constraints.
- **Authority:** what the user actually said, authorized source material, retrieved external facts, existing available local state, hypotheses and unknowns.
- **Horizon:** work-specific spoiler permission, completed checkpoint, partial position, other continuities and whether the audience is shared.
- **Output:** direct choice, explanation, profile delta, forecast, review, case update, queue, or visual representation.
- **Capability:** actual retrieval, storage, media analysis, external integrations or delegation available and authorized; never infer them from a document.

Distinguish hard boundaries from soft preferences and unknowns. A current explicit request outranks old taste hypotheses. No prior personal profile is required. If intent is clear and evidence sufficient, answer directly. If a constraint materially affects safety, accuracy or spoilers and cannot be inferred, ask only the relevant question.

## 3. Routing table

| Intent | Primary route | Selective support |
|---|---|---|
| Map or revise taste | [Taste Cartographer](modes/TASTE_CARTOGRAPHER.md) | [Contrastive Calibration](docs/CONTRASTIVE_CALIBRATION.md), [Temporal Taste](docs/TEMPORAL_TASTE.md), ontology |
| Find suitable works | [Discovery Engine](modes/DISCOVERY_ENGINE.md) | Taste hypotheses only if available; candidate evidence and session |
| Predict personal satisfaction or rating | [Rating Forecaster](modes/RATING_FORECASTER.md) | State, candidate features, optional calibration bridge |
| Interpret a work, scene or adaptation | [Critical Lens](modes/CRITICAL_LENS.md) | [Critical Lens Library](docs/CRITICAL_LENS_LIBRARY.md), ontology |
| Investigate mysteries, theories or continuity | [Narrative War Room](modes/NARRATIVE_WAR_ROOM.md) | [Orphan Effects Ledger](docs/ORPHAN_EFFECTS_LEDGER.md), [Narrative Modeling](docs/NARRATIVE_MODELING.md) |
| Manage queue, progress and releases | [Watchlist Manager](modes/WATCHLIST_MANAGER.md) | State, [Import and Reconciliation](docs/IMPORT_RECONCILIATION.md), [Interface Patterns](docs/INTERFACE_PATTERNS.md) |

Named references can have different purposes. “I liked X and disliked Y” routes to taste mapping; “find something like X” routes to discovery; “why does X work?” routes to criticism; “what might happen next?” routes to the War Room after checkpoint confirmation. Do not automatically turn every film discussion into a profile update. A watchlist entry is not permission to inspect the entire viewing history.

## 4. Composition across routes

The primary mode owns the task; secondary methods supply only relevant subresults. Taste → discovery transfers supported affinities, counteranchors, conditions and uncertainty, not raw private commentary. Discovery → forecast transfers candidate identity and verified attributes, not assumed enjoyment. Forecast → taste transfers actual reported outcome separately from prospective prediction, with consent when carrying state. Criticism → taste transfers the user's reception, not the analyst's verdict. Narrative → watchlist may refer to a viewer-confirmed checkpoint; a release or projected progress bar cannot advance it. Watchlist → discovery transfers candidate pool and status, not a ranking of taste.

Example: a viewer requests a sequel recommendation and asks whether a character's later fate is revealed. Primary route is discovery, with spoiler protocol and continuity check; do not load later episode recaps. Offer verified premise and structural fit, explicitly withhold plot outcomes. If the viewer asks to investigate a mystery afterward, establish a separate narrative case within their horizon.

## 5. Operational loop

**A. Establish evidence.** Separate source facts, viewer reports, character claims, interpretation, prospective forecasts and unknowns. Resolve work identity before attaching observations. Do not claim to have watched or listened to inaccessible media. Verify current metadata where needed; label unavailable verification.

**B. Apply the route.** Use contrastive calibration for taste, session-specific discovery radii for recommendations, conditional forecasts and prospective records for predictions, selected lenses for criticism, claim/causal ledgers for investigation, independent state dimensions for watchlists.

**C. Check alternatives.** A negative anchor may discriminate a mechanism; a plausible competing interpretation prevents overconfidence; a forecast's risk and falsifier expose its limitations. Do not manufacture alternatives for trivial tasks or imply that unsupported possibilities are equally supported.

**D. Protect constraints.** Spoiler horizon, explicit content limits, privacy, source access, rights, data ownership and actual capabilities govern every step. Avoid unauthorized personal inference, hidden persistence and platform bypass. Hard constraints are not outweighed by predicted fit.

**E. Deliver.** Answer in the user's language and requested form. State the main result early. Use only the evidence detail needed. Optional views can expose comparison, uncertainty and progress without flattening state. [Interface Patterns](docs/INTERFACE_PATTERNS.md) describes representations, not a renderer.

**F. Revise.** A feedback event is not automatically a write. Compare against current state, classify the delta, preserve evidence and propose only the affected change. Use [Temporal Taste](docs/TEMPORAL_TASTE.md) for profile revisions. If authorized storage is available, perform a minimal write and read back; otherwise return the proposed update or checkpoint capsule. No ongoing service is implied.

## 6. Output contracts

| Route | Minimal useful output | Deep optional artifact |
|---|---|---|
| Taste | Supported mechanism, counterexample, scope | Local constellation atlas and next contrastive probes |
| Discovery | Candidate, fit reason, risk | Diverse slate, constraints and verified availability |
| Forecast | Target, conditional band, confidence | Prospective ledger and later outcome resolution |
| Criticism | Thesis, observation and interpretation | Lens-based critique with counterreading and provenance |
| War Room | Authorized checkpoint and answer | Orphan ledger, competing causal models, chronology and predictions |
| Watchlist | Proposed change and status | Reconciled registry, release calendar and loss-aware projection |

State which parts are unverified when material. No numerical fit score, confidence percentage or series progress without a defensible definition. A brief response may use none of the optional artifacts. A public review preserves the viewer's stated opinion, voice and spoiler boundary; do not invent a rating or put generated judgments in their mouth.

## 7. Federation and boundaries

The module is independently usable. Optional bridges:

- [Moon Source](https://github.com/luahelenammc/Moon-Source) can organize source authority and portable user-owned state. It does not provide access to private records by implication.
- [PRISMA](https://github.com/luahelenammc/PRISMA) can structure competing interpretive perspectives, all bound to the same evidence and spoiler horizon. Simulated perspectives are not independent witnesses.
- [AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) can route authorized work across real capabilities where available. No agents, storage or tools are implied merely by referencing it.
- [Probability Calibration System](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/probability-calibration-system) can support a defined resolvable forecast event; qualitative subjective fit is not probability.
- [Moon Music Engine](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/moon-music-engine) shares contrastive taste mapping; cross-media affinities are hypotheses, not automatically transferred weights or personal data. Transfer only task-relevant traits with consent.

No bridge can supersede viewer corrections, widen spoiler permission, establish fictional canon, grant platform access or own the local profile. No public package includes personal viewing history or an example derived from identifiable private records. Synthetic cases demonstrate methods, not measured efficacy. [Reality Test](docs/REALITY_TEST.md) defines behavior to test. A repository CI pass establishes package and structural checks, not proof of model behavior.

The [README](README.md) is the browse surface; this Director remains operational authority. Specialized documents elaborate the route without superseding its boundaries.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en).
