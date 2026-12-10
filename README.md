<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# 🌙 Moon Cortex

**AI domain systems that adapt to the situation, not the other way around.**

A budget is not always a spreadsheet. A difficult support situation is not just a checklist. An uncertain outcome is not automatically a percentage. An image request is not always solved by adding adjectives to a prompt.

**Moon Cortex starts with the real problem.** It is an open public family of domain-specific methods that help AI reconstruct what matters, select useful capabilities, and produce an appropriate result under the user's control.

Each module has its own job, entry point, boundaries, and output. **Moon Cortex is not one universal chatbot, a compulsory runtime, or a collection of interchangeable prompt templates.**

The **Moon-Cortex repository remains the applied-systems body**. The new [Moon Cortex Federation Atlas](ECOSYSTEM.md) maps its relationship to independent public architectures and verifies registered links; it does not move their content or take over their authority.

**[Architecture ecology atlas](ECOSYSTEM.md)** · **[Atlas em português](ECOSYSTEM.pt-BR.md)** · **[Choose a module](#choose-a-module)** · **[Give a module link to AI](docs/USE_WITH_AI.md)** · **[How to start](#getting-started)** · **[Explore the architecture](ARCHITECTURE.md)** · **[Public boundary](PUBLIC_BOUNDARY.md)**

## 🌌 The Moon AI ecosystem

Five independently usable public architectures with complementary roles. Moon Source, AOP and Moon Agentic form a closely integrated governance family. Follow the path that fits your task; combine them selectively, without treating the family as a mandatory stack.

- 🌙 **[Moon Source](https://github.com/luahelenammc/Moon-Source)** — context, source authority and continuity.
- 🧭 **[Moon Cortex](https://github.com/luahelenammc/Moon-Cortex)** — applied domain systems for concrete needs. **← You are here**
- ⚙️ **[AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol)** — model-neutral orchestration across available models, tools and execution surfaces.
- 🕸️ **[Moon Agentic](https://github.com/luahelenammc/Moon-Agentic)** — federated agentic governance (release candidate).
- 🔮 **[PRISMA](https://github.com/luahelenammc/PRISMA)** — documentary reconstruction and clearly labeled perspective and persona exploration.

[See how the five relate](ECOSYSTEM.md).

<!-- MOON-AI-ECOSYSTEM-BOOTSTRAP -->
**New to the Moon AI ecosystem?** Use the [Personalized AI Setup Bootstrap](AI_ECOSYSTEM_BOOTSTRAP.md) to get a clear introduction to the five architectures and recommendations grounded in your own available context.
<!-- /MOON-AI-ECOSYSTEM-BOOTSTRAP -->

## Choose a module

You don't need to understand the architecture first. Start with what you want to accomplish.

| Your situation | Domain module | What you can get | Direct access / ZIP fallback |
|---|---|---|---|
| **My finances are scattered** across paydays, bills, cards, obligations, reserves, or statements. | 💸 **[Financial Living System](modules/financial-living-system/README.md)** | A proportionate, user-owned living financial system for tracking timing, commitments, and reconciliation. | [First use](modules/financial-living-system/ADAPTIVE_FINANCE_BOOTSTRAP.md#first-use) · [ZIP](downloads/financial-living-system.zip) |
| **I need to navigate support**, services, institutions, family dependencies, or overlapping practical barriers. | 🧭 **[Social Support Navigation System](modules/social-support-navigation-system/README.md)** | A clear first route, owners and checkpoints, or a bounded case state, Resource Pack, or Support Handoff when warranted. | [First use](modules/social-support-navigation-system/SOCIAL_SUPPORT_NAVIGATOR.md#first-use) · [ZIP](downloads/social-support-navigation-system.zip) |
| **I need to reason about an uncertain outcome** without confusing a hunch, evidence, confidence, and probability. | 📊 **[Probability Calibration System](modules/probability-calibration-system/README.md)** | A bounded forecast and update conditions; quantitative estimates only when the evidence and method justify them. | [First use](modules/probability-calibration-system/PROBABILITY_CALIBRATOR.md#first-use) · [ZIP](downloads/probability-calibration-system.zip) |
| **I want to create or edit an image, or explain knowledge visually.** | 🎨 **[Moon Image Cortex](modules/moon-image-cortex/README.md)** | Its Visual Director routes pictorial work or the subordinate [Moon Vector Cortex](modules/moon-image-cortex/vector-cortex/README.md) for structured visual composition. | [First use](modules/moon-image-cortex/VISUAL_DIRECTOR.md#first-use) · [ZIP](downloads/moon-image-cortex.zip) |
| **I want to map my musical taste**, discover new music, or create original songs from my taste or real references. | 🎼 **[Moon Music Engine](modules/moon-music-engine/README.md)** | User-owned taste cartography, ethical reference distillation, original music prompts, protected lyrics and generator repair. | [First use](modules/moon-music-engine/MUSIC_DIRECTOR.md#first-use) · [ZIP](downloads/moon-music-engine.zip) |
| **I want to discover films or series**, understand my taste, follow a story without spoilers, or organize viewing. | 🎬 **[Moon Movie Taste Engine](modules/moon-movie-taste-engine/README.md)** | Conditional taste cartography, personalized discovery, qualitative forecasts, criticism, narrative investigation and watchlist state. | [First use](modules/moon-movie-taste-engine/MOVIE_DIRECTOR.md#first-use) · [ZIP](downloads/moon-movie-taste-engine.zip) |
| **I want to conceive, create, redesign or maintain a Blogger / Blogspot publication.** | 🛠️ **[Blogger Engineering System](modules/blogger-engineering-system/README.md)** | Clarify what the blog is for, discover a suitable existing theme, adapt it lawfully, then preserve, test and maintain the site. | [First use](modules/blogger-engineering-system/BLOGGER_DIRECTOR.md#first-use) · [ZIP](downloads/blogger-engineering-system.zip) |
| **I need to find and buy something**, compare sellers, confirm availability or plan pickup. | 🛒 **[Moon Acquisition Cortex](modules/moon-acquisition-cortex/README.md)** | Product and supplier discovery, evidence-aware total cost, basket comparison and user-controlled contact handoff. | [First use](modules/moon-acquisition-cortex/ACQUISITION_DIRECTOR.md#first-use) · [ZIP](downloads/moon-acquisition-cortex.zip) |

**Each module is independently usable.** Give its public GitHub module or canonical-entry URL to an AI with web/repository access (Plan A). Its README explains the field, and the **canonical entry** governs operative first use. If that AI cannot retrieve the required files, provide the module's ZIP instead (Plan B). There is no mandatory repository-wide installation or universal Cortex package.

## Agent Skills

Each module also offers an optional [installable skill ZIP](downloads/skills/), with its method and complete module snapshot. Choose the individual skill on the module page; installation depends on your AI environment. The existing module ZIPs remain available for ordinary attachment or offline reading.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/cortex-map-dark.svg">
  <img src="assets/readme/cortex-map-light.svg" alt="A real need leads to one of eight Moon Cortex systems: finance, social support navigation, probability calibration, image direction, music creation, cinematic taste, blog conception and engineering, or acquisition planning. Each produces a user-controlled local result.">
</picture>

## What makes it a Cortex system?

The common idea is **field before form**: discover the actual situation before deciding what format, procedure, or capability it needs.

The [local interface-composition example](examples/interface-composition/README.md) demonstrates two synthetic cases as a fact comparison or next-step handoff. It runs without a backend and saves no data.

**Real situation → domain reconstruction → selective capability → appropriate local result → feedback and revision**

That shared movement can yield very different systems:

| Module shape | Why it is different |
|---|---|
| **Living system** · Finance | Obligations, timing, reserves, credit, and reconciliation may require interconnected ongoing state rather than a one-time budget. |
| **Navigation system** · Social support | A fragmented situation may need a first useful institutional door, functional support map, owner, checkpoint, or safe handoff rather than a large database. |
| **Calibration method** · Probability | An estimate needs a defined outcome, evidence, provenance, uncertainty, and revision criteria. Sometimes a qualitative answer is the correct result. |
| **Visual direction system** · Images | A visual goal requires choosing a medium, composition, reference role, specialist method, and QA. Actual image rendering depends on an external tool. |
| **Taste + music direction system** · Audio | A listener may own a corrigible conditional Taste State, explore affinities, distill real references and selectively inform original songs; actual audio rendering depends on an external generator. |
| **Taste + narrative system** · Moving images | A viewer may map conditional taste, discover and evaluate works, investigate stories within a spoiler horizon and maintain a private viewing state. |
| **Acquisition system** · Shopping | Product fit, branch evidence, total cost and human contact become a feasible plan without automatic transactions. |
| **Blog conception + legacy web engineering** · Blogger | A new publication needs a purpose and editorial shape, then a suitable existing theme to adapt; a live site needs source identity, XML-aware changes, authorized deployment and verified rollback. |

The architecture provides a common discipline, **not a requirement that every module copy the same file tree, data model, workflow, or runtime**.

## Getting started

1. **Pick the domain above.** You can start from a practical problem rather than a module name.
2. **Plan A: paste the chosen module's GitHub URL into your AI conversation.** Ask the AI to open the canonical entry and retrieve only the supporting files needed for your task. If the environment cannot open the URL, **Plan B: download and attach that module's complete ZIP**. Confirm what was actually read; a link alone does not load files. [Copy-ready instructions](docs/USE_WITH_AI.md).
3. **Describe the real situation and your goal.** Share only the information and source material you are authorized and comfortable using. The module determines what additional context is actually needed.
4. **Use the output in your own context.** Keep continuing records, decisions, and generated local state with you or your authorized workspace. Revise when the situation changes.

A downloaded module is documentation and, where included, optional reference code. **It does not automatically install an AI model, connect accounts, grant permissions, run in the background, or validate its own results.** Any real tool operation needs the capability and authorization to exist.

## Shared design commitments

| Principle | What it means in practice |
|---|---|
| **Field before form** | Understand the real problem before deciding on a dashboard, list, score, image, or system. |
| **Domain identity matters** | Every module has its own responsibility and limits; one successful module is not a template forced onto another field. |
| **One authoritative entry** | A human-friendly README can explain the module, but the canonical entry owns its operational method and First use. |
| **Link-first access, complete fallback** | Prefer live GitHub URLs and selective retrieval when the AI has access. Use the complete ZIP for offline, blocked or unsupported retrieval; load only task-relevant files in either case. |
| **Access is not activation** | A documented method or available connector is not automatically required, enabled, or authorized. |
| **Local sovereignty** | The resulting state and decisions should remain under the user's or authorized project's control. |
| **Claims follow evidence** | A specification, a synthetic example, a passing test, a rendered result, and measured external impact are different kinds of evidence. |

See the [architecture](ARCHITECTURE.md) and [module design contract](docs/MODULE_DESIGN_CONTRACT.md) for the detailed public rules.

## Moon Cortex, Moon Source, and you

These are related, but they do different jobs.

| Layer | Responsibility |
|---|---|
| **Moon Cortex atlas** | A **discovery and interoperability layer**: it maps public relationships and checks only registered cross-repository routes. |
| **Moon-Cortex repository** | The **applied-system body**: eight domain modules with their own methods, entries, boundaries, tests and local outputs. |
| **[Moon Source](https://github.com/luahelenammc/Moon-Source)** | The **context-governance body**: source authority, freshness, provenance, transport, mutation and succession methods when intentionally applied. |
| **[Adaptive Orchestration Protocol](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol)** | An independent, model-neutral method for routing execution across real capabilities. It has no required dependency on this repository. |
| **[PRISMA](https://github.com/luahelenammc/PRISMA)** | Independent adaptive perspective and persona engine; [canonical method](https://github.com/luahelenammc/PRISMA/blob/main/PRISMA.md) and [public release candidate](https://github.com/luahelenammc/PRISMA/releases/tag/v0.1.0-rc.1). |
| **The user or authorized project** | The final owner of local facts, state, permissions, choices, domain canon and continuing operation. |

Moon Source remains an optional method bridge for these modules, **not** the owner of Moon Cortex and not a required permanent runtime. The atlas references independent projects; it does not install them or change their release authority.

## What's public, and what isn't?

This repository provides eight documented domain modules, their portable packages, examples, integration guidance, and evidence-based limitations.

**User data stays under user control.** Do not commit personal records, credentials, identity images, or sensitive case information. Published examples are fictional; capability and performance claims require supporting evidence.

| Publication state | Meaning |
|---|---|
| **Active public modules: 8** | The eight modules in [Choose a module](#choose-a-module) have public entry points and individual ZIP packages. |
| **Public pre-release** | Methods, scope, evidence limits, and packaging remain open to responsible revision. |
| **Module catalog** | [Module overview](PREVIEW.md) summarizes the eight available systems and their entry points. |
| **Federation atlas** | [ECOSYSTEM.md](ECOSYSTEM.md) maps public architectures without making them dependencies; [Portuguese version](ECOSYSTEM.pt-BR.md). |
| **Access and transport** | Direct public GitHub links are the default access route; one complete, module-specific ZIP per active module is the fallback, with no mandatory all-in-one package. |
| **Structural grammar** | MSL 5.1-compatible Markdown-native public surfaces. |

Read the full [public boundary](PUBLIC_BOUNDARY.md) before reusing sensitive workflows or making deployment claims.

## Explore the repository

| Looking for… | Open |
|---|---|
| **The eight modules and their files** | [modules/](modules/) |
| **Portable downloads** | [downloads/](downloads/) |
| **Overall architecture** | [ARCHITECTURE.md](ARCHITECTURE.md) |
| **Map independent public architectures** | [Federation Atlas](ECOSYSTEM.md) · [Português (Brasil)](ECOSYSTEM.pt-BR.md) |
| **How to design or revise a module** | [Module Design Contract](docs/MODULE_DESIGN_CONTRACT.md) |
| **Which names and paths remain stable** | [Repository Naming and Versioning](docs/REPOSITORY_NAMING_AND_VERSIONING.md) |
| **Privacy, permission and evidence rules** | [PUBLIC_BOUNDARY.md](PUBLIC_BOUNDARY.md) |
| **Available module overview** | [PREVIEW.md](PREVIEW.md) |
| **Licenses, attribution, and reuse terms** | [LICENSING.md](LICENSING.md) · [NOTICE](NOTICE) |
| **Release and repository history** | [CHANGELOG.md](CHANGELOG.md) |
| **Related context architecture and creator's work** | [Moon Source](https://github.com/luahelenammc/Moon-Source) · [Professional site](https://www.luahelena.com.br/ia/?lang=en) |

**Moon Cortex was created by Lua Helena Moon Martins Cardoso (Moon).** Some public materials were developed through AI-assisted coauthorial work with **Áurion**; Moon retains final human authority.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
