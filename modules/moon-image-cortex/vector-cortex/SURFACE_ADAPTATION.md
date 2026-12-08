<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Surface adaptation and evidence

Choose the deliverable the user actually needs and verify the surface before promising its behavior. Visual reasoning, visual composition, image generation, code execution and application rendering are separate capabilities.

| Surface | Use when | Evidence ceiling / fallback |
|---|---|---|
| **Conversation-native answer** | The user needs an explanation, comparison or compact diagram in the chat and that client exposes a suitable visual form. | Inspect the visible answer when possible. If native rendering is unverified, provide clear text/Markdown and do not claim GenUI execution. |
| **Markdown or Mermaid** | A static, portable explanation or supported diagram is enough. | Source structure and repository preview are distinct from rendered behavior. Keep a prose fallback and verify links. |
| **Document or slides** | Reading, review or presentation layout is the requested destination. | Inspect the exported/rendered pages when layout matters; content writeback alone does not prove page fit. |
| **SVG or deterministic chart** | Exact geometry, labels, data or reusable vector artwork is explicitly required. | Validate formulas, values, units, accessibility and actual renderer output. Do not substitute an image model for exact data. |
| **HTML or application** | The user requests executable code, an app, persistence or a separately distributable interactive artifact. | Test in the actual runtime. HTML source is not proof of a deployed or interactive application. |
| **Image renderer** | The requested result is a generated or edited image. | Route to the pictorial branch and the actual available image tool; inspect returned pixels. A diagram brief is not an image. |
| **Map or specialized tool** | Geography or a domain-specific operation materially requires it. | Verify provider, data, access and output. A map mockup does not prove geocoding or live map behavior. |

## Honest state labels

Use the existing shared execution states: direction prepared, prompt prepared, rendered, inspected and repaired. For structured content, also distinguish source mapping, composed text/diagram, actual surface render, visual inspection and operated interaction. Never promote a source file, mockup, static preview or self-description into evidence of native chat support, persistence, deployment or successful control behavior.

When a requested surface is unavailable or unverified, preserve meaning in an accessible fallback and state the material limit briefly. Do not emit HTML/CSS/JS, an image, an external site or a file unless the request or task requires it.

<!-- MOON-CORTEX-PUBLIC-STAMP -->
