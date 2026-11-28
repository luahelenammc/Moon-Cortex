<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Interface Composition Reference

**Role:** repository-level applied reference. This is not a sixth Moon Cortex module, a module package, an AI renderer, or a hosted service.

The reference demonstrates a small applied question: once a domain module has reconstructed a field, how can its established facts be arranged for a useful reading task without changing their authority?

## Responsibility boundary

The domain module remains responsible for its operational meaning. This reference only selects a presentation for already-labeled facts and derives a bounded view from a synthetic fixture.

The [Moon Source Visual Semantic Projection guide](https://github.com/luahelenammc/Moon-Source/blob/b5a0df7dba2bdbccd57799140a73012d5ee57af7/docs/CONVERSATION_NATIVE_VISUAL_EXPLANATION.md) owns the source-to-surface semantics. This example uses that guide as a reference; it does not define a second projection schema. It also does not route model or product capabilities, and it does not reproduce ChatGPT's internal interface.

```text
domain facts and their evidence labels
                 ↓
reader task → choose comparison or handoff
                 ↓
compose a labeled, accessible view
                 ↓
read back the displayed facts and limitations
```

## Two synthetic adapters

| Domain | Source facts | Derived view | Boundary |
|---|---|---|---|
| Financial Living System | A fictional statement amount and fictional local record, stored as integer cents | Exact difference and a review state when the values disagree | No bank link, account mutation, or claim that the record has been reconciled |
| Probability Calibration System | A fictional unresolved event with no current source or resolution criteria | Evidence and unknowns remain visible; no numeric probability is assigned | No forecast, base rate, live source, or predictive claim |

Both cases are marked synthetic in the page. The controls select which fixture and view to display. They do not edit the fixture, save information, or call an external service. The deterministic logic is in [`compose.mjs`](../examples/interface-composition/compose.mjs); the runnable page and its test are in [`examples/interface-composition/`](../examples/interface-composition/README.md).

## Surface and readback

The specimen is a standalone, static browser page. It uses native labeled select controls, visible text labels for status, system light/dark colors, keyboard focus styles, and a narrow-screen layout. The page requires no account, API key, package install, framework, or backend. Its test checks the derived views, fixture immutability, and basic accessibility/privacy guards; it does not claim cross-browser visual QA or external validation.

The repository's five-module map and first-use routes remain authoritative in the [README](../README.md), [architecture](../ARCHITECTURE.md), and each module's canonical entry. No new module, registry entry, ZIP, Agent Skill, or runtime is created here.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](../LICENSING.md) · [Moon Source](https://github.com/luahelenammc/Moon-Source) · Questions, suggestions, or proposals? See the [repository README](../README.md).
