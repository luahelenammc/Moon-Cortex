<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Interface Patterns and Loss-Aware Visualization

A useful interface makes a decision or uncertainty legible. It does not need to display the entire state. These are platform-neutral presentation patterns, not a UI runtime, generated application or promise of interactivity.

## Choose by intent

| Intent | View | Required distinction |
|---|---|---|
| Compare tonight's options | Small slate or comparison matrix | Hard limits, fit, risk and confidence |
| Explore taste | Constellation map or grouped hypothesis cards | Evidence, conditions and counterexamples |
| Forecast | Conditional fit summary or prospective ledger | Predicted vs observed, target and confidence |
| Critique | Focused reading with observation and interpretation | Evidence vs analysis |
| Investigate narrative | Claim ledger, causal graph or parallel timeline | Canon, report, hypothesis and horizon |
| Manage queue | List, calendar, progress display | Intent, viewing, access and denominator |
| Reconcile import | Coverage and conflict table | Displayed vs captured vs mapped |

Use accessible labels, not color alone. Do not represent qualitative confidence as an exact percentage or a numerical chart without defined units. A constellation map is conceptual, not a metric space; distance and size must not imply quantified affinity unless supported. A graph edge must distinguish confirmed relation and hypothesis. A timeline must identify order type. A progress bar needs numerator, denominator and scope, or be omitted.

## Canonical state vs projection

For every nontrivial view declare: canonical fields read; transformation; labels and units; omitted fields; whether edits are reversible; where changes write; conflict policy. Do not reconstruct lost state from a projection. Example: a single status button can mark intent, but it cannot silently change viewing and favorite. A chart of currently released episodes cannot imply eventual series completion.

A compact UI can hide historical events, alternative hypotheses or missingness; retain them in local state and make the limitation clear where it affects a decision. Never include unauthorized personal information in a shared view. Hide spoiler-bearing titles, thumbnails, future nodes and link labels; do not rely on collapsed content for protection.

## Progressive disclosure

Start with the decision, add the essential reasons, and reveal evidence or state details only when requested or needed. For simple requests, ordinary prose is enough. For analytical tasks, tables may outperform decorative cards. If an actual native visual capability is present and suitable, use it honestly; otherwise return readable Markdown, a text graph or a specification. Never claim a rendered chart, working button, saved state or installed app without evidence. Optional [AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) can route real execution only when authorized and available.

## Synthetic projection

Canonical record: 5 completed episodes, current episode at 20%, 8 released episodes, eventual total unknown, user interested, legal access unknown. Compact view: “5 of 8 released episodes complete; E06 at 20%; series total unknown.” No combined percentage unless a convention is stated. The view omits interest and access without changing them. If user taps a hypothetical “finished E06” control, the actual implementation must validate authorization and record the changed viewing state; do not infer an update from merely displaying the control.

For narrative graphs, give the authorized horizon and legend in the view. For taste, display a counterexample alongside the strongest hypothesis. For predictions, preserve the original band even after actual rating appears. These visual conventions serve evidence, not spectacle.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en).
