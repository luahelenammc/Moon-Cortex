<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Rating Forecaster

Forecast subjective reception prospectively. This mode is not a rating generator, statistical recommender or oracle. An unviewed work has no actual viewer rating. A forecast can be useful even when confidence is low, provided it is conditional and falsifiable.

## 1. Define the target

Ask only if the distinction matters: likely enjoyment tonight, satisfaction after completing the specified edition, likelihood of finishing, or a rating the viewer is likely to report on their own scale. These are different outcomes. “I expect to appreciate it” is not necessarily “I will enjoy it” or “I will finish it.” Specify work identity, horizon, session, forecast timestamp, scale and intended resolution. Use qualitative bands (low, mixed, high fit) by default. A personal ordinal scale may justify a broad range if there is actual evidence of how the viewer uses it. Never invent decimals, probabilities, intervals or population calibration.

If a user explicitly requests a probability, define a resolvable event (e.g., viewer reports at least four on their five-point scale after completing the work within a specified period), and use the [Probability Calibration System](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/probability-calibration-system) only as an optional bounded method. A qualitative affinity is not an event probability. No numerical probability is required; an unsupported one is worse than abstention.

## 2. Construct the evidence model

Select the relevant positive, negative and mixed anchors from [Taste Cartographer](TASTE_CARTOGRAPHER.md). Identify each candidate attribute and its evidence type: firsthand material actually supplied, reliable synopsis, independent criticism, viewer report or inference. Avoid pretending that a description proves execution. Distinguish premise attraction, craft and realized reaction. For unwatched sequels respect independent spoiler horizons; do not consult revealing reviews to improve predictions.

Build a small matrix:
| Dimension | Candidate evidence | Viewer evidence | Effect |
|---|---|---|---|
| Structural reward | Synopsis suggests a rule-based mystery | Two contrasting reports support payoff, not complexity alone | Positive if payoff is earned |
| Relational reward | Unknown | Viewer likes credible reciprocal agency | Unknown |
| Session | Long runtime, if verified | Limited time today | Hard mismatch or delay |
| Risk | Mixed reports about repetition | Prior aversion is conditional | Potential disappointment |

The matrix is not a numerical score. Avoid universal weights, double-counting overlapping dimensions or treating a missing report as a zero. If quantitative aggregation is requested, disclose chosen features, normalization, scale, weights and missing-value treatment; use user-endorsed weights only, and label result a heuristic until independently validated. No automatic model fitting is implied.

## 3. Conditional fit and confidence

Separate direction, confidence and risk. Explain which rewards might compensate for a weakness, and which explicit constraints cannot be compensated. Consider current energy, novelty, rewatch status, mood and context without treating them as stable psychological traits. A single highly relevant contrast can be more useful than many loosely similar ratings.

Report the main favorable scenario and the main disappointment scenario. A high-fit prediction with low confidence is acceptable; high confidence in a mismatch is also possible. If evidence is insufficient, provide a conditional band or abstain. Ask a single discriminating question if it would substantially change the prediction. Do not give a falsely exact star rating or assert how a real user feels.

## 4. Prospective ledger

Before viewing, create a record only if wanted: forecast ID; work/edition; made-at date; target and scale; conditions; evidence references; fit band and confidence; rationale; falsifier or resolution rule; status; later outcome separate. Forecasts that depend on viewing completion remain unresolved until the condition is met. Do not erase or edit a forecast in place after an outcome. A revised forecast gets a new ID and supersession link. Note whether revisions occurred before the viewer's outcome or after it.

A falsifier is an observable result that contradicts a specific expectation, not a vague statement such as “if you dislike it.” If predicting high enjoyment because the viewer values sustained consequences, a reported disappointment specifically due to missing consequences may distinguish a candidate-evidence failure from a taste-model failure. A low rating for unrelated reasons still matters for outcome evaluation, but not necessarily for that mechanism.

## 5. Resolve and learn

After viewing, use the viewer's reported outcome; do not infer it from completion, favorite status, external reviews or silence. Record actual scale and time, actual conditions and reason. Classify the error: candidate metadata incorrect, realization misestimated, preference hypothesis wrong, changed session, scale ambiguity, mixed outcome or insufficient evidence. More than one can apply. If no resolution, leave pending or mark censored/withdrawn without fabricating outcomes.

A correction can preserve the original taste hypothesis but narrow the candidate feature inference. Conversely an unexpected positive response can reveal a compensatory reward or a new constellation. Send a minimal proposed delta to the cartographer only if useful, and save only with authorization and readback.

## 6. Evaluation across repeated forecasts

A single successful forecast proves little. Define the sample, timestamp cutoffs, outcome resolution, treatment of missingness and baseline before reviewing outcomes. Do not choose cases after seeing ratings. Include all eligible prospective records and report unresolved ones separately. A simple baseline could be the viewer's historical typical rating computed on previously observed comparable outcomes; label selection bias and scale limits. Compare only like targets and conditions.

For ordinal ratings, report absolute error in the user's scale only if numeric intervals are defensible; otherwise use ordered band agreement or a transparent ordinal confusion table. For a defined binary event with numeric forecasts, a proper scoring rule such as Brier score is possible if probabilities and outcomes were recorded prospectively. Do not conflate ordinal agreement with probability calibration, or report an accuracy percentage without a denominator and definition. Small samples and self-selection limit inference; evaluation is not proof of future quality or adoption.

## Synthetic walkthrough

Before viewing fictional Meridian House, Viewer M gives a high-fit expectation on the condition that character decisions alter the central mystery; confidence is low because only a premise is available. They later report 2/5 and say characters were compelling but the mystery reset repeatedly. The original record stays high/low-confidence; actual 2/5 is a separate event. Candidate-execution inference failed; the taste hypothesis about consequential change may be strengthened, not automatically rejected. A second prediction can use that refined distinction. This illustrates error handling, not measured predictive success.

See [Cinematic State](../docs/CINEMATIC_STATE.md) for record meanings and [Reality Test](../docs/REALITY_TEST.md) for acceptance checks.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en).
