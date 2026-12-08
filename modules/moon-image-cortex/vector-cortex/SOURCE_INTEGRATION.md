<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Source integration and reuse

Moon Vector Cortex centralizes applied composition methods. It does not transfer semantic authority from source or runtime owners.

| Existing body | Reuse decision | Responsibility retained |
|---|---|---|
| [Moon Source · Conversation-native Visual Explanation](https://github.com/luahelenammc/Moon-Source/blob/main/docs/CONVERSATION_NATIVE_VISUAL_EXPLANATION.md) | `reuse_by_reference`; adapt its morphology selection, visual truth, fallback and readback. | Moon Source owns VSP and the source-to-projection contract. |
| [Moon Source Language](https://github.com/luahelenammc/Moon-Source/blob/main/portables/msl/MOON_SOURCE_LANGUAGE.md) | `reuse_by_reference`; apply proportional form and surface projection. | MSL remains the structural grammar; no new schema is introduced. |
| [Visual Director](../VISUAL_DIRECTOR.md) | `reuse`; add a structured route while keeping the single general entry. | Visual Director owns task routing across image, vector, hybrid and other outputs. |
| [Visual state and compilation](../docs/VISUAL_STATE_AND_COMPILATION.md) | `shared_component`; reuse temporary task state and evidence distinction. | Cortex owns visual state; do not copy another state model. |
| [Visual QA and repair](../docs/VISUAL_QA_AND_REPAIR.md) | `shared_component`; add truth and accessibility checks for structured visuals. | Cortex owns cross-route visual QA. |
| [Tool and renderer contract](../docs/TOOL_AND_RENDERER_CONTRACT.md) | `shared_component`; reuse execution-state claims. | Available tools and surface capability determine what was actually run. |
| [Moon Source Context Bridge](../docs/MOON_SOURCE_CONTEXT_BRIDGE.md) | `adapt`; add VSP and Vector Composer navigation. | Optional bridge; no runtime dependency or automatic source access. |
| AOP | `no_delta`; an orchestration consumer only if it changes surface/tool strategy. | AOP retains orchestration semantics and authorization. |
| PRISMA and Moon Agentic | `no_delta`; possible consumers, with no present integration change required. | Interpretation and agentic governance stay in their respective owners. |

This family name describes applied structured visual intelligence, not mathematical embedding vectors, a renderer, a new root module or a proprietary UI implementation. Public examples use synthetic content only.

<!-- MOON-CORTEX-PUBLIC-STAMP -->
