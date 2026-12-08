<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Morphology Atlas

Reusable visual forms are selected by cognitive task, not applied as fixed templates. Every form must preserve semantic truth, readable labels, uncertainty and an accessible textual path.

| Form | Cognitive job and useful encoding | Inputs, limit and fallback | Anti-pattern and repair |
|---|---|---|---|
| **Comparative cards or aligned columns** | Compare a small set of alternatives; align the same criteria and give equivalent facts equivalent positions. | Needs comparable options and named criteria. Missing criteria remain blank/unknown. Fallback: short paired bullets. | Equal-looking cards imply equal importance when evidence differs. Add a justified hierarchy or state the difference in evidence. |
| **Timeline** | Show order, duration or dated events; horizontal position means time only when dates or order support it. | Needs dates/order and temporal scope. Uncertain dates are marked approximate. Fallback: ordered list. | Even spacing implies equal elapsed time. Use proportional spacing only with reliable durations, otherwise label sequence without duration. |
| **Semantic matrix** | Locate items across two meaningful dimensions; axes name categories or scales. | Needs defensible dimensions and placements. Qualitative positions do not become scores. Fallback: grouped table. | Unlabeled quadrants or precise dots imply measurement. Name axes and use ranges/categories when precision is unsupported. |
| **Concentric or nested layers** | Explain containment, scope or nested responsibility. | Needs a real inside/contains relation. Fallback: indented hierarchy. | Rings imply priority, cycles or causal layers without evidence. Label each boundary and state whether nesting is conceptual. |
| **Hierarchy tree** | Show parent-child, classification or reporting structure. | Needs explicit membership and direction. Unresolved branches remain open. Fallback: nested bullets. | Vertical placement is mistaken for authority or value. Label the relation and avoid rank language unless sourced. |
| **Proportional composition** | Compare quantities through area, length or count. | Needs values, units, denominator and valid arithmetic. Missingness and rounding are disclosed. Fallback: exact labeled values. | Decorative areas look quantitative. Use a chart only when mapping is consistent and readable; otherwise use a table. |
| **Intersections / overlap** | Show shared membership or overlapping conditions. | Needs set membership and clarity about whether overlap size is quantitative. Fallback: list shared and unique elements. | Venn area implies volume without counts. Use labeled regions and state “not to scale” where appropriate. |
| **Maturity steps** | Show staged progression when stages and order are defined. | Needs a source-backed stage model and transition meaning. Fallback: named ordered list. | Steps imply universal progress or a score. Attribute the model and allow stalled, skipped or alternative paths. |
| **Parameter exploration** | Show how changing a real input alters a derived output. | Needs an actual function, input bounds and update behavior. Fallback: static scenarios with the calculation shown. | Fake sliders or arbitrary values imply interactivity. Remove controls unless the surface actually operates them. |
| **Directed flow** | Show sourced sequence, decision branches or causality. Arrow direction means the labeled relationship. | Needs actors/states and edge meaning. Fallback: numbered steps with conditions. | Decorative arrows invent cause or approval. Label edges (“causes”, “routes to”, “may follow”) and distinguish proposal from fact. |
| **Dependency map** | Explain prerequisites or dependencies between parts. | Needs explicit dependencies and direction. Fallback: dependency bullets. | Crossing lines obscure what blocks what. Reduce nodes, group by layer and label critical edges. |
| **Qualitative contrast** | Distinguish positions, experiences or evidence types without numeric ranking. | Needs stable categories and clear basis of comparison. Fallback: concise contrastive prose. | Red/green or badges invent severity or approval. Use neutral labels and explain the source of each distinction. |
| **Icon-guided grouping** | Support recognition or scanning with one consistent icon per meaningful category. | Needs familiar, accessible symbols and accompanying labels. Fallback: labeled headings. | Icons decorate or carry the only meaning. Remove redundant icons and never make color/icon the sole label. |
| **Series or distribution chart** | Show change over time or spread across cases. | Needs ordered observations, units, interval and a defensible scale. Fallback: labeled values/table. | Cropped axes, smoothed gaps or false precision distort the signal. Show scale, missingness and uncertainty; inspect at target size. |

## Combining forms

Pair forms only for distinct jobs: a timeline plus a small comparison may show when options differ; a diagram plus source note may show both relation and provenance. A table is often best for exact lookup. Do not turn it into a dashboard merely to appear visual.

## Micro-specimen

For a **synthetic** two-step document review, a directed flow may show `Draft → Review`, with the edge labeled “review requested.” It does not imply approval, publication or that a review actually happened. If no diagram renderer is available, use the same labels as a two-item sequence.

<!-- MOON-CORTEX-PUBLIC-STAMP -->
