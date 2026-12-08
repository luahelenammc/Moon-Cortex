<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Visual QA and repair

QA begins from the stated brief and actual available file. A checklist cannot prove a render that was never produced.

## Structured composition checks

For a diagram, chart, hierarchy or conversation-native composition, inspect the semantic projection before its polish:

- Every position, line, color, area, icon and label has an intended, source-supported meaning; no decorative arrow adds cause or approval.
- Exact values, denominators, units, time ranges, scales, missing data and uncertainty agree with the source. Qualitative comparisons carry no invented score.
- The main claim, supporting relationship and caveat have a readable order; labels are legible at the actual target size and the answer remains understandable without color alone.
- A real control changes a meaningful input or state. If it was not operated, report interaction as unverified; a mockup or source file is not proof.
- Compare against the requested surface. Markdown, HTML, preview, native chat rendering and persistent deployment are separate evidence states.

Choose the smallest repair that fixes the observed semantic or visual defect. If the actual chat renderer is inaccessible, preserve a readable text fallback and mark that inspection limit.

## Shared inspection order

1. **Artifact identity:** Is this the actual returned file, correct version, and intended crop/size?
2. **Brief fidelity:** Are subject, hierarchy, framing, meaning and protected details preserved?
3. **Technical quality:** Are there visible defects in edges, anatomy, lighting, texture, type, tiling or crop?
4. **Factual and rights review:** Are numbers, wording, source roles, consent and marks correct?
5. **Claim calibration:** Separate observed image properties from assumptions and renderer or model claims.

A repair states the defect, the smallest affected region or rule, and what remains unchecked.

## Photo and render symptoms

Watch for inconsistent reflections or shadows, impossible lens perspective, plastic or waxy texture, smudged micro-detail, over-sharpened halos, repeated forms, invented text, and detail that changes identity or scene facts. A soft-but-sharp look, flattened high-frequency texture, waxiness, or repeated tiles are symptoms, not proof of a cause.

The appearance of texture degradation does not establish its cause. Treat watermark causation as **unverified**. Do not infer provenance from texture, promise a watermark cure, or give watermark-removal/evasion instructions. If symptoms are present, reduce global micro-detail, simplify high-frequency textures, test a clean lower-detail render, or repair one local region. These are quality controls, not provenance tools.

## Tiling and mosaic QA

Use a repeated pattern only with a source whose rights and quality permit it. Before repeating, inspect source borders, resolution and tile-to-neighbor continuity. After assembly, inspect a contact sheet and seams at both native and enlarged scale. Check for repeated distinctive artifacts and crop drift. If a seam is structural, fix the source tile or mask; do not hide a poor tile under more texture.

## Text and typography QA

If wording matters, supply exact text separately and use deterministic typesetting when available. Check spelling, punctuation, line breaks, contrast, hierarchy, safe margins and legibility at intended display size. If the image model produces approximate lettering, report that the text is not verified and offer a deterministic correction route.

## Shared-axis weather/temperature fixture

This public example is a calculation fixture only; it is not a weather service or live forecast.

Use one Celsius axis from 0 °C to 40 °C for low, mean and high values. For a horizontal bar with width 400 px, marker position is:

position_px = ((value - minimum) / (maximum - minimum)) × width_px

Synthetic inputs: minimum 0 °C, maximum 40 °C, low 12 °C, mean 18 °C, high 23 °C, width 400 px.

- Low marker: (12 − 0) / (40 − 0) × 400 = 120 px, or 30%.
- Mean marker: (18 − 0) / (40 − 0) × 400 = 180 px, or 45%.
- High marker: (23 − 0) / (40 − 0) × 400 = 230 px, or 57.5%.

The range segment spans low to high. Place the mean marker by its value on the same ruler; do not center it decoratively and do not give low, mean and high unrelated scales. Check units, axis endpoints, numerical labels, rounding and placement after rendering. Calculations should be deterministic and independently verified before drawing.

## Anti-house-style check

If recent outputs are actually available, compare their palette, composition, motif, medium and focal treatment. Repeat a family only when the brief warrants it. Otherwise, do not invent a comparison. Choose alternatives because they fit the subject, not to satisfy random variety.

## Repair protocol

- Text error: correct the text in deterministic layout if possible.
- Global texture failure: simplify global detail or material count.
- One local defect: isolate the affected region and protect the rest.
- Wrong visual thesis: reconstruct and reroute; micro-edits cannot fix a bad brief.
- Rights or consent gap: stop use of that source; request authorized material or make an independent direction.
- No renderer or no actual artifact: return instructions only and label the render absent.

## Diagnostic taxonomy for real output

Classify the **visible symptom** before deciding on a repair. Similar-looking images can fail for different reasons: no source image, poor reference resolution, optical blur, compression, global denoising, unrequested semantic regeneration and local texture repetition all require different actions. Do not claim to know a generator's internals from visual appearance alone.

| Symptom | How it appears | First useful check | Smallest reasonable repair |
|---|---|---|---|
| **Soft-but-sharp paradox** | Edge outlines look sharp while skin, fabric, hair or vegetation has little genuine microstructure | Compare with original at matching scale; distinguish resolution/compression and aesthetic filtering | Return to source, reduce global smoothing and limit restoration scope |
| **Plastic or waxy skin** | Pores flattened, material gloss uniform, natural color variation erased | Is retouch or invented beauty filtering permitted? | Reduce face treatment and preserve source texture |
| **Hair/fabric material loss** | Hair groups into sculpted clumps; cloth weave disappears | Review original region and focus plane | Repair only the target region at controlled strength |
| **Mosaic / texture tiling** | Leaf, wall, garment or grass detail repeats recognizable micro-patterns | Inspect crops across multiple locations | Simplify procedural detail or locally replace the repeated material |
| **False sharpening** | Bright/dark halos around edges and crunchy noise | Compare edge profiles at native scale | Lower or remove sharpening; avoid sharpening already degraded pixels |
| **Geometry or identity drift** | Changed facial proportions, furniture shape, limb placement or viewpoint | Compare protected facts with source | Reject full reconstruction and restore original protected content |
| **Text, icon or numerical drift** | Incorrect letters, invented numbers, misaligned chart markers | Verify exact copy and independent numerical calculations | Typeset text deterministically or redraw measured graphics |
| **Seams and masks** | Halos or lighting discontinuity at replacement boundary | Inspect mask boundary and surrounding light | Correct boundary only, preserving the rest |

### A practical severity rubric

- **Minor:** a small visible defect confined to an unprotected edge or surface; one local repair is reasonable.
- **Moderate:** repeated patterns, soft-but-sharp material failure or noticeable artifact over a meaningful region; reduce processing strength, return to source or simplify the medium.
- **Severe:** person no longer recognizable, significant facts changed, scene geometry replaced or large regions corrupted; reject result and restart from the preserved original or revise the brief.

### Texture realism beyond “more detail”

High resolution does not guarantee natural microstructure. Natural surfaces vary by local causes: skin pores differ with light and anatomy; cloth has weave direction and wear; foliage has irregular scale, species and depth; pavement and plaster show nonrepeating spatial weathering. Avoid global prompts like “ultra-detailed everywhere” when the actual problem is material credibility. Use a focal hierarchy so background detail may legitimately resolve less sharply than the subject.

### Distinguish provenance from image quality

Visual smoothness, repeated detail or soft sharpness **cannot establish** a watermark, provenance fingerprint or a specific renderer's hidden processing. This module addresses visible image quality, not watermark detection or removal. An unknown causal explanation stays unknown.

### Before/after comparison procedure

1. Match crop, orientation, dimensions and display scale.
2. Identify protected regions and note what the user authorized to change.
3. Scan whole-frame composition for unexpected additions and removals.
4. Inspect material crops in skin, hair, fabric, foliage and repeated patterns.
5. Verify lighting/reflections and any local edit seam.
6. For legible public content, separately inspect actual words, typography and numbers.
7. Decide accept, local repair, full rejection or insufficient evidence. Record what was **actually inspected**.

### Repair request format

`artifact_and_version` · `observed_defect` · `affected_region` · `protected_regions` · `most_plausible_noncausal_description` · `smallest_repair` · `comparison_result` · `unverified_items`.

**Example:** “Source photo and generated edit align in composition, but fine hair strands become waxy in the upper right. Restore material continuity only in that region; do not change face, background or crop. Confirm by comparing the corrected crop to the original.”

**Stopping rule:** once a defect exceeds the scope of a local correction or an unverified source assumption is essential, stop retrying and return to the Visual Director for a new direction.

## Persistent synthetic-texture failures: bounded retries

A visibly tiled image does not establish why the renderer produced that texture. Repeated observations across independent outputs, altered prompts or fresh sessions are evidence of **recurrence**, not evidence of session-to-session transfer, a hidden watermark, a particular model mechanism or a guaranteed platform-wide defect. Community reports may contextualize a symptom; they do not validate its cause or a universal fix.

**Differentiate before repair:** (a) microfacets, speckles or patterned high-frequency material repeated across crystals, foliage, fabric or stone; (b) false sharpening and edge halos; (c) compensatory blur or denoising that erases subject material; (d) graphic-looking internal marks represented as though they were volumetric inclusions. These can coexist but require distinct quality judgments. A cleaner silhouette with blurred substance is not a verified repair of a texture problem.

**Controlled comparison:** record the brief, actual output, material regions affected and one meaningful change in the attempted remedy. A new conversation, stronger negative wording, lower-detail directions, or a clean text-only restart are *tests*, not promised cures. Inspect at the intended display size and at a reasonable enlarged crop. Do not inherit defective generated pixels as if they were clean source evidence.

**Stop-loss gate:** when the same material defect remains consequential after at most **two bounded corrective attempts**, stop proposing near-identical rerenders. Preserve the best user-approved artifact as an optional reference, label the unresolved limitation, and offer an alternative only if it changes the strategy materially: simpler material count, isolated objects, authorized non-generative finishing, or another available renderer. Avoid another “magic prompt” and do not imply that a fresh chat alone resolves the failure. This is a conservative workflow limit, not a claim about a generator's internal algorithm.

**Evidence ceiling:** visual QA establishes observed symptoms and comparison results, not model causality, guaranteed photorealism or broad benchmark performance. Keep user-specific source images and case records out of the public package.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
