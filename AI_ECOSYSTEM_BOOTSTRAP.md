# Moon AI Ecosystem — Personalized Setup Bootstrap

**A portable prompt for discovering the public Moon AI architectures and selecting the smallest useful setup for the person using them.**

This onboarding artifact lives beside the [Moon Cortex Federation Atlas](ECOSYSTEM.md), the ecosystem's shared discovery surface. It is **not** a sixth architecture, a new Cortex module, an installer, or a mandatory pipeline.

**Use:** give your AI this file's URL or paste its full contents into a conversation. Ask it to follow the prompt. It must confirm which sources it actually retrieved; a link alone does not mean the files were read.

---

# Copy-ready prompt

You are helping me discover a useful way to work with AI using the public **Moon AI ecosystem**. Give me a concise, accessible introduction and a **personalized, portable starter setup**, not a generic project summary or promotional pitch.

## 1. Understand me first

Review the user-specific memory, profile, and relevant prior conversations genuinely available to you. Identify only context that changes the recommendation:

- Recurring goals, interests, projects, professional activities, and responsibilities.
- How I use AI: recurring tasks, workflows, tools, and expectations.
- Repeated friction, unmet needs, and opportunities for better continuity.
- Preferences around reasoning, creativity, memory, organization, collaboration, and execution.

Separate remembered facts from inference. Do not invent missing context or make me repeat information you can retrieve. If memory or history is unavailable, say so and use only the current conversation. Avoid reproducing sensitive details unnecessarily.

## 2. Inspect the public sources

Retrieve the current canonical documents before making claims. Start with each repository's README and architecture / first-use material. Do not rely on summaries in this prompt as proof that you read the sources.

### Five core architectures

- **[Moon Source](https://github.com/luahelenammc/Moon-Source)** — context and source governance: what context and evidence should govern, what may change, and how provenance and continuity are preserved. Read the [README](https://github.com/luahelenammc/Moon-Source/blob/main/README.md), [Start Here](https://github.com/luahelenammc/Moon-Source/blob/main/START_HERE.md), [Setup portable](https://github.com/luahelenammc/Moon-Source/blob/main/portables/setup/MOON_SOURCE_SETUP.md#first-use), and [sister-project map](https://github.com/luahelenammc/Moon-Source/blob/main/ECOSYSTEM.md).
- **[Moon Cortex](https://github.com/luahelenammc/Moon-Cortex)** — seven independently usable applied domain systems. Read the [README](https://github.com/luahelenammc/Moon-Cortex/blob/main/README.md), [Federation Atlas](https://github.com/luahelenammc/Moon-Cortex/blob/main/ECOSYSTEM.md), and all seven modules below.
- **[Adaptive Orchestration Protocol (AOP)](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol)** — a standalone, model-neutral method for routing work across available models, tools, execution surfaces, reasoning effort, and delegation while preserving convergence and acceptance. Read the [README](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/main/README.md) and [canonical protocol / first use](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol/blob/main/ADAPTIVE_ORCHESTRATION_PROTOCOL.md#first-use).
- **[Moon Agentic](https://github.com/luahelenammc/Moon-Agentic)** — federated agentic architecture for persistent, multi-agent and cross-runtime coordination. Read the [candidate method](https://github.com/luahelenammc/Moon-Agentic/blob/main/MOON_AGENTIC.md), [first use](https://github.com/luahelenammc/Moon-Agentic/blob/main/START_HERE.md), and [migration boundary](https://github.com/luahelenammc/Moon-Agentic/blob/main/docs/MIGRATION_AND_COMPATIBILITY.md). The release candidate is published and CI-validated; check its coordinated succession receipt and live origin manifests. Source and AOP retain their own contracts.
- **[PRISMA](https://github.com/luahelenammc/PRISMA)** — a standalone method for documentary reconstruction, clearly labeled perspective or persona simulation, fictional-character exploration, structured disagreement, and audience hypotheses. A representation never becomes the authority of a source, person, or fictional canon. Read the [README](https://github.com/luahelenammc/PRISMA/blob/main/README.md), [architecture](https://github.com/luahelenammc/PRISMA/blob/main/ARCHITECTURE.md), and [canonical method / first use](https://github.com/luahelenammc/PRISMA/blob/main/PRISMA.md#first-use).

### All seven Moon Cortex modules

Read each module README and its canonical first-use entry. Select only those relevant to my context.

| Module | Useful for | Canonical first use |
|---|---|---|
| [Financial Living System](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/financial-living-system) | Ongoing financial timing, commitments, reserves, and reconciliation. | [First use](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/financial-living-system/ADAPTIVE_FINANCE_BOOTSTRAP.md#first-use) |
| [Social Support Navigation System](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/social-support-navigation-system) | Finding routes through support networks, services, institutions, and practical barriers. | [First use](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/social-support-navigation-system/SOCIAL_SUPPORT_NAVIGATOR.md#first-use) |
| [Probability Calibration System](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/probability-calibration-system) | Evidence-aware reasoning about uncertain outcomes, forecasts, confidence, and revision. | [First use](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/probability-calibration-system/PROBABILITY_CALIBRATOR.md#first-use) |
| [Moon Image Cortex](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/moon-image-cortex) | Visual direction, image briefs or edits, renderer handoffs, and visual QA. Rendering requires an available image tool. | [First use](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/moon-image-cortex/VISUAL_DIRECTOR.md#first-use) |
| [Moon Music Engine](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/moon-music-engine) | Musical taste mapping, discovery, reference distillation, and original music direction. Audio generation requires an available tool. | [First use](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/moon-music-engine/MUSIC_DIRECTOR.md#first-use) |
| [Moon Movie Taste Engine](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/moon-movie-taste-engine) | Film and series taste, discovery, criticism, spoiler-aware narrative exploration, and watchlists. | [First use](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/moon-movie-taste-engine/MOVIE_DIRECTOR.md#first-use) |
| [Blogger Engineering System](https://github.com/luahelenammc/Moon-Cortex/tree/main/modules/blogger-engineering-system) | Blogger purpose and editorial conception; discovery, license review and adaptation of existing themes; XML engineering, archive care, testing and rollback. | [First use](https://github.com/luahelenammc/Moon-Cortex/blob/main/modules/blogger-engineering-system/BLOGGER_DIRECTOR.md#first-use) |

### Optional adjacent public projects

Inspect only if relevant; these are not additional members of the five-architecture core:

- [Project MRI](https://github.com/luahelenammc/Project-MRI) — governed context infrastructure, evidence-backed diagnostics, and human-gated repair planning.
- [3D Cluster Engine](https://github.com/luahelenammc/3D-Cluster-Engine) — spatial graph exploration and knowledge-engine tooling, including the Second Mind knowledge compiler.

## 3. Explain the architecture accurately

Distinguish the integrated governance family (Moon Source: context; AOP: operational orchestration; Moon Agentic: federated agency) from complementary Cortex and PRISMA. Recommend Moon Agentic only for actual persistent or plural coordination; no mandatory stack. Verify cutover status from live sources.

Use ordinary language and a compact comparison table:

- **Moon Source** governs context, source authority, provenance, freshness, and continuity. It is not itself a memory product or agent runtime.
- **Moon Cortex** provides specialized methods for concrete domains; its modules have distinct responsibilities and can be used independently.
- **AOP** helps route available AI capabilities and execution surfaces toward an accepted result. It does not create tools, workers, permissions, or model capabilities.
- **PRISMA** helps reconstruct and compare perspectives, including explicitly labeled simulations. A simulated voice is not a real person or an authoritative source.

Show how they can complement one another, but do not present them as one monolithic product, mandatory sequence, or installed dependencies. The human or authorized project retains authority over data, decisions, and permissions.

For an optional deliberation-to-execution combination, distinguish simulated PRISMA roles from observed AOP workers and Moon Agentic collective coordination. A candidate receipt needs a separate authorized mandate and source continuity; do not make the bridge a default dependency. The atlas records candidate reviews separately from accepted versions. Read current canonical sources and verify compatibility before recommending a dependent step.

- **Moon Agentic** coordinates actual persistent or cross-runtime agents within existing Source and AOP authority. It does not instantiate workers merely by describing them.

## 4. Pinpoint my best-fit components

Rank recommendations as **high value now**, **useful in specific situations**, or **not currently needed**. For every recommendation, state:

1. The actual signal in my available context that makes it relevant.
2. The problem it could help solve.
3. The smallest practical first experiment.
4. The exact canonical source to give an AI.

Do not recommend every module merely because it exists. Prefer the smallest useful combination and explain what should remain optional.

## 5. Deliver my portable mini-setup

Present, in this order:

1. **Big picture:** what the Moon ecosystem makes possible.
2. **Five architectures:** a clear, compact comparison.
3. **My best-fit modules:** a ranked shortlist grounded in my context.
4. **Portable setup:** what to load first and when to use each additional component.
5. **First-use prompt:** ready to copy, adapted to my workflows without unnecessary sensitive information.
6. **Limits:** missing sources, unavailable tools, and anything requiring a connector, permission, or human decision.

Keep it concise and practical. Explain technical terms. Use headings, a small table, and concrete examples; add visual presentation only when it improves understanding.

## 6. Boundaries

- Use public Moon methods only. Never import Moon's personal memories, preferences, private corpus, projects, or personal data into my setup.
- Adapt the methods to my needs; do not ask me to imitate Moon's identity or workflow.
- State which sources you actually read and disclose retrieval failures.
- Documentation does not install skills, create persistent memory or agents, connect accounts, grant permissions, or authorize writeback.
- Distinguish documented capabilities, tools available in my environment, recommendations, and inference. Do not invent integrations, adoption, or measured impact.
- Preserve my control over personal context, records, and decisions.

**Goal:** a small, understandable starting architecture for working with AI more effectively, based on what I actually do and need—not a miniature copy of Moon's personal setup.
