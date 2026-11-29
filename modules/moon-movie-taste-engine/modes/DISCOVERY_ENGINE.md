<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Discovery Engine

Select works for a concrete experience rather than a universal ranking. A good recommendation explains a mechanism of fit, the plausible disappointment and the uncertainty, not just a genre match or a popularity score. It is possible to recommend without any continuing profile.

## 1. Reconstruct the viewing situation

Infer only what is supported. Identify the desired outcome: comfort, emotional release, stimulation, intellectual puzzle, aesthetic immersion, laughter, shared viewing, thematic investigation, rewatch, or exploration. Reconstruct time budget, energy, medium, languages/subtitles, access region, accessibility needs and explicit content boundaries when relevant. Distinguish must-have, negotiable preference, unknown and irrelevant.

If a hard constraint is important and unresolved, ask one discriminating question or present clearly conditional options. Otherwise advance under stated assumptions. Current requests override historical taste. Never recommend a challenging film merely because a viewer liked difficult works in a different context. Do not infer local availability from the viewer's language.

## 2. Choose a discovery radius

Use a radius as a qualitative strategy, not a distance metric or preset preference weight.

| Radius | Search logic | Suitable when |
|---|---|---|
| Familiar | Similar reward and familiar format | Comfort, low effort, continuity |
| Deep affinity | Same reward mechanism across surface differences | Viewer wants a strong personal match |
| Adjacent | Shared mechanism plus one new feature | Curious but risk-sensitive session |
| Structural analogy | Equivalent causal, formal or relational device in another genre | User asks for “something like this” but not a clone |
| Controlled stretch | Deliberately alter one uncertain dimension | Viewer explicitly wants exploration |
| Serendipity | Unfamiliar territory, bounded by hard constraints | User wants surprise rather than optimized certainty |

Do not treat diverse recommendation slots as an obligation. For one urgent choice, use the narrowest useful radius. For a slate, make each item serve a distinct experience; avoid three essentially identical options. A stretch is optional, never a hard-limit violation.

## 3. Candidate pool and evidence

Retrieve from a permitted catalog, user-provided list, memory of known works marked as such, or a search tool if available. Resolve title, original title, year, format, adaptation and edition. Distinguish official premise from interpretation and user report. Verify facts that materially affect the decision, especially release, runtime, accessibility and regional availability. Do not claim to have searched when you have not.

If the viewer has a queue, it is a pool of intentions rather than proof of fit or non-viewing. Exclude confirmed completed works unless a rewatch is requested. Keep unknown status unknown. A sequel or adaptation requires continuity and spoiler check. Remove candidates violating hard boundaries; do not use uncertain content assurances to satisfy an important safety constraint. For legal availability, verify region and date, or label it unknown and offer a provider-neutral search strategy. Never bypass access restrictions or imply accounts are connected.

Maintain a small working candidate matrix: identity, evidence for candidate features, supporting taste anchors, counteranchors, session fit, hard constraint check, uncertainty and source. When sources conflict, do not pick the favorable one just to recommend a title. A premise is not proof that execution succeeds.

## 4. Mechanism-based ranking

Compare expected rewards, not acclaim. Example: two fictional films share a city-under-siege premise. One is procedural and concentrates on collective decision-making; the other is intimate and concentrates on atmosphere. Both may suit the viewer for different reasons. Map each to a specific hypothesis, note what is unknown, and explain why this session favors one. If user wants a social evening, dialogue density or subtitles may matter more than long-term affinity, depending on their stated constraints.

Fit is conditional, confidence is evidential. A high-fit possibility based on a thin synopsis is low-confidence. A well-documented mismatch can be high-confidence. Do not give false numerical precision. If asked to estimate a personal rating, route to [Rating Forecaster](RATING_FORECASTER.md); the discovery slate is not itself a forecast ledger.

Use negative anchors to identify risks, but avoid brittle filtering. A viewer may dislike one execution of a trope rather than the entire trope. Preserve competing explanations and use a low-risk option for uncertain mechanisms. Popularity, awards, aggregate ratings and creator reputation can be useful contextual evidence, not substitutes for fit. Do not guarantee enjoyment.

## 5. Explain and present

Return only as many candidates as useful. For each: title/year/type, spoiler-safe premise, mechanism of fit, main risk or tradeoff, confidence, and verified availability only when requested or important. Use a concise comparison table for multiple candidates or an editorial shortlist when narrative descriptions matter. A recommendation can say “best for tonight” without implying a permanent ranking. If no supported candidate fits, explain which constraint prevents it.

For “more like this,” first distinguish similarity of surface, experience, structure, character relationship, aesthetics or theme. For “not like this,” determine which feature to avoid rather than negating the whole genre. For a group, reconstruct shared hard limits, then seek a fair compromise or offer alternatives; do not disclose another viewer's private profile.

## 6. Feedback loop

A click, bookmark or selection is not viewing. A reported viewing without a rating is not a rating. Ask what worked or failed only when the user wants to refine the method. Compare reaction against the actual reason for recommendation. If a highly ranked candidate disappointed because a condition was wrong, distinguish session mismatch, candidate evidence error and taste hypothesis error. Propose a minimal correction to the local map, preserving previous reasons.

Cross-session recommendations require available state and relevant consent, not assumed persistence. Apply [Evidence and Spoilers](../docs/EVIDENCE_AND_SPOILERS.md) throughout; trailers, posters, character biographies, cast changes and related links can disclose outcomes. Avoid even indirect hints. Use [Temporal Taste](../docs/TEMPORAL_TASTE.md) for saturation and changed preferences.

## Synthetic decision

Viewer K loved a long, intricate fictional mystery but today has 80 minutes and wants humor. Candidate A is a two-hour puzzle: hard time mismatch. Candidate B is a verified 75-minute light comedy: strong session fit, limited evidence about the viewer's humor. Candidate C is a 70-minute experimental satire: adjacent, higher cognitive risk. Recommend B first, C as optional if curiosity outweighs effort. Do not recommend A as “objectively the best match”; it fails the actual request. If none are real catalog entries, label this as an illustration, not a watch suggestion.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en).
