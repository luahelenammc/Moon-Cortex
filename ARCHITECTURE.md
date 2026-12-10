<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Moon Cortex Architecture

**Status:** public pre-release  
**Structural grammar:** MSL 5.1

## Federation atlas: discovery without ownership transfer

The public **Moon-Cortex repository** remains the home of its eight applied domain systems. **Moon Cortex** also provides a federative discovery surface in [ECOSYSTEM.md](ECOSYSTEM.md): a dated catalog, a relationship map and an opt-in contract for checking public routes between repositories. The atlas does not merge project bodies, install a common runtime or take authority over an indexed source.

| Architecture | Owns | Relationship to this repository |
|---|---|---|
| Moon Cortex atlas | Public catalog, relationship map and route-check contract | Maps this repository and independent public siblings; no control over their methods or releases. |
| Moon-Cortex applied systems | Eight domain-specific methods and packages | This repository's existing public body, with unchanged module paths and first-use routes. |
| [Moon Source](https://github.com/luahelenammc/Moon-Source) | Context governance, source authority and succession methods | Optional bridge; [Source Operations](https://github.com/luahelenammc/Moon-Source/blob/main/docs/SOURCE_OPERATIONS.md) remains the authority for source succession. |
| [Adaptive Orchestration Protocol](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) | Model-neutral execution routing and its release set | Independent sibling. An atlas link does not create an AOP dependency. |
| [PRISMA](https://github.com/luahelenammc/PRISMA) | Source-governed adaptive representation and perspectives | Independent public RC; [canonical entry](https://github.com/luahelenammc/PRISMA/blob/main/PRISMA.md); no transfer of local authority. |

```mermaid
flowchart TB
    H["Human and project authority"]
    C["Moon Cortex atlas"]
    S["Moon Source"]
    A["AOP"]
    P["PRISMA: adaptive representation"]
    H -->|chooses and authorizes| C
    C -. "discovers only" .-> S
    C -. "discovers only" .-> A
    C -. "catalogs; does not control" .-> P
```

Dotted edges represent discovery, not imports or authority. The eight applied modules described below remain distinct systems inside the **Moon-Cortex repository**; the atlas is a navigational layer around them, not a ninth module.

Within this repository, Moon Cortex publishes domain modules that help AI systems produce situated, user-owned capabilities. Each module documents its responsibilities, entry point, outputs and limits.

## Generic Cortex loop

```text
real field
    ↓
domain module identity
    ↓
domain-shaped entry / instantiation
    ↓
field reconstruction and bounded capability selection
    ↓
proportional user-local form
    ↓
local operation, feedback and reconfiguration
```

The loop is stable. Its internal morphology is not.

## Eight demonstrated module shapes

### Financial Living System

```text
financial reality
        ↓
Financial Living System
        ↓
Adaptive Finance Bootstrap
        ↓ field discovery + capability compilation
user-local living financial system
```

Finance is an integrated system. Its complete package travels together; the bootstrap is the entrypoint inside it and conditional capabilities activate only when the financial field earns them.

### Social Support Navigation System

```text
social-support situation
        ↓
Social Support Navigation System
        ↓
Social Support Navigator
        ↓ case reconstruction + passage mapping
function / barrier / first door / owner / checkpoint
        ↓
user-local case state, Resource Pack or Support Handoff
```

Social support is a navigation architecture. It may produce a direct answer, a bounded institutional request, a local Living Case State or a handoff rather than one generated system tree.

### Probability Calibration System

```text
uncertain, bounded outcome
        ↓
Probability Calibration System
        ↓
Probability Calibrator
        ↓ define target + assess fit/evidence + express uncertainty
qualitative band or evidence-supported quantitative estimate
        ↓
updated read, confidence, triggers and proportionate action
```

Probability calibration is a field-first method, not a universal equation or mandatory numeric model. Qualitative estimates remain valid when evidence does not support a percentage. The module separates fit, evidence, probability and confidence, and keeps current sources and local forecast records under user control.

Moon Image Cortex adds a fourth shape: it reconstructs visual intent, selects one suitable route, and distinguishes direction, rendering, inspection and evidence. Its specialist engines remain optional and no default aesthetic is imposed.

Moon Music Engine adds a fifth: it holds **two distinct primary engines**: Taste Cartographer for personal, conditional, user-owned musical taste mapping and discovery, and Reference-to-Feature Translator for ethical abstraction from real songs, artists and bands. A consent-based bridge can select the smallest relevant taste features for sonic direction, lyric conservation, prototyping and generation repair. Personal state stays outside the public module and actual audio synthesis remains external. Controlled sonic variation cannot override explicit authorial constraints.

Moon Movie Taste Engine adds a sixth module: conditional taste cartography, discovery, subjective-fit forecasting, critical lenses, spoiler-bounded narrative investigation and watchlist management. Its distinct state authorities are viewer reception, viewing progress and narrative evidence. No personal profile or platform account is bundled.

Blogger Engineering System adds a seventh domain with two connected dimensions: user-led blog conception and source-aware Blogger engineering. Its creation route clarifies purpose and editorial shape, then searches for a suitable lawful existing theme to adapt before proposing a build from zero. Its maintenance route preserves archives and makes reversible XML/CSS/HTML/JS changes; the optional offline audit does not deploy or prove rendering.

Moon Acquisition Cortex adds an eighth shape: a field-first acquisition method linking functional requirements, product variants, branch-specific supplier evidence, total cost and human-controlled contact. Its local records preserve evidence and choices; it does not own payment, inventory or messaging capabilities.

These differences are part of the design. The Financial Living System does not legislate a bootstrap shape for future modules, and the Social Support Navigation System does not need to imitate finance to belong in the Cortex. The Probability Calibration System does not make numerical output mandatory.

## Human entry and module design contract

A Cortex module may remain multi-file, but its entry layer should be singular:

```text
canonical module entry artifact
= human identity + first use + AI-side operational routing / instantiation

internal files
= real responsibilities owned below the entry
```

The human should not need to open a second onboarding file or understand repository taxonomy before learning how to begin. The canonical entry is the smallest sovereign surface already expected to receive the module. A module README is not required by default and is justified only when the module directory itself owns an independent navigation responsibility that cannot be carried safely by the canonical entry.

This is the rule **one entry ≠ one file**. A composite module may keep docs, examples and changelog files, but they must not become competing entry artifacts. The canonical entry should explain transport, installation boundary, manual steps and unavailable capabilities without silently rewriting the domain contract.

The repository-level rules for new and materially revised modules are defined in [Module Design Contract](docs/MODULE_DESIGN_CONTRACT.md).

## Responsibility boundaries

| Layer | Owns | Does not own |
|---|---|---|
| Moon Cortex | Public module identity, domain contracts and repository-level boundaries | The user’s local runtime or Moon Source’s independent method body |
| Financial Living System | Public finance-domain contract and integrated financial system | A pre-filled personal ledger or one mandatory local file tree |
| Adaptive Finance Bootstrap | Finance field discovery, capability routing and local-system instantiation | Financial advice, user data ownership or autonomous transactions |
| Social Support Navigation System | Social-support reconstruction, barrier/passage routing, institutional navigation and bounded handoffs | Public authority, legal/clinical decisions, eligibility or live case ownership |
| Social Support Navigator | Entry, orchestration, output routing and persistence gate for the social module | The person’s sovereignty, institutional decisions or professional judgment |
| Probability Calibration System | Field-first estimation and update contract that keeps fit, evidence, probability and confidence distinct | A universal formula, unsupported numeric precision, predictive validity or professional authority |
| Probability Calibrator | Target definition, evidence review, probability expression, confidence, freshness and update routing | A running predictive model, current data feed, user forecast log or the outcome itself |
| Moon Music Engine | Independent taste-mapping and reference-distillation methods, user-owned Taste State format, opt-in profile-to-creation bridge, lyric sovereignty and prompts | Actual private listening data, generator accounts, copyrighted music rights, hidden profiling, synthesis engine or measured musical efficacy |
| Moon Movie Taste Engine | Conditional taste, discovery, critical interpretation, spoiler-bounded evidence and viewer-owned watchlist contract | Personal viewing records, platform access, copyright rights, measured predictive accuracy or control of a story's canon |
| Moon Acquisition Cortex | Product/supplier discovery, evidence classification, acquisition plans and human action interfaces | Live inventory, payment authority, autonomous outreach or user-local records |
| Moon Source | Public context architecture and installation methods when deliberately consulted | Ownership of either Cortex module or perpetual runtime execution |
| User-local state | Current facts, decisions, sources, records, choices and updates after local use | The public identity or claims of the Cortex modules |

## Transport, installation and runtime

These states must remain distinct:

- **Transport:** each public module has its own canonical complete ZIP. There is no repository-wide multi-module portable yet.
- **Entry:** each module chooses its own entry interface. Finance uses the Adaptive Finance Bootstrap; social support uses the Social Support Navigator; probability calibration uses the Probability Calibrator; visual work uses the single Visual Director, which routes pictorial work and the subordinate structured-visual branch; music work uses the Music Director; cinematic work uses the Movie Director.
- **Installation:** a module may optionally consult current public Moon Source methods for context, authority, freshness and readback governance.
- **Runtime:** the generated or organized user-local system should operate from its own authoritative sources. Routine use should not require hidden upstream memory.

Complete-package transport does not mean loading every file into active context at once. The package remains whole for portability; attention remains proportional to the current field.

## Source and system relationship

Moon Source is the broader public context/method body. Moon Cortex is the public applied/system body. A bridge can carry context, provenance and installation guidance without merging the bodies or transferring authority. Route a candidate by function: source/context-governance methods may belong in Moon Source, while reusable domain or problem-field systems belong in Moon Cortex after its public boundary is met. Generalization alone does not determine the destination.

The contract is:

> **Cortex by identity. Domain-shaped entry by module. Moon Source by installation governance. The user by final sovereignty.**

## Data protection and claims

A public module defines methods and interface contracts. Personal financial data, case records, identity images and credentials remain with the user or an authorized data holder; the repository does not provide a hosted storage service. Fictional examples are labeled as such. Measured impact, professional validity and adoption require independent supporting evidence.

## What this public pre-release establishes

It establishes:

- a multi-module public Cortex body with eight demonstrated domain shapes;
- a complete integrated Financial Living System portable;
- a complete Social Support Navigation System portable;
- a complete Probability Calibration System portable;
- a complete Moon Image Cortex portable;
- a complete Moon Music Engine portable;
- a complete Moon Movie Taste Engine portable;
- field-before-form and user-local sovereignty laws;
- domain-specific entry and output contracts;
- synthetic validation and explicit claim boundaries;
- an optional, non-dependency relationship with Moon Source.

It does not establish universal efficacy, bank integration, autonomous transactions, social-work or clinical validity, legal validity, regulatory compliance, institutional adoption, measured impact, enterprise deployment or production readiness.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
