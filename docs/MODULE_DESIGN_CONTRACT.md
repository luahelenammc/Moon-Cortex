<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Moon Cortex Module Design Contract

A public Cortex module must be understandable, enterable and safely usable without requiring the newcomer to learn the repository taxonomy first.

**MSL profile:** 5.1-compatible Markdown-native module-contract surface; entry, authority and local-sovereignty boundaries remain explicit.

## Domain identity before copied morphology

A module earns its shape from its domain. Do not copy the file tree, bootstrap, state model, output family or runtime assumptions of another Cortex module merely because that module already works.

Every module must identify:

- the real field it serves;
- its domain responsibility;
- its canonical operational entry;
- the boundaries it must not cross;
- what local state or output the user should own after use;
- what evidence supports its public claims;
- what remains hypothetical, synthetic, unvalidated or jurisdiction-dependent.

A new module should add a domain capability, not a renamed template.

## Human facade and embedded first use

A composite public module should normally expose two clearly different surfaces:

```text
module README
= human browse + presentation + directory navigation

canonical entry
= operational + semantic + embedded First use authority
```

The README should let a visitor understand what the module is, when it is relevant, **which public GitHub URL to give an AI first**, where the ZIP fallback lives, what major children exist and where authority lives. It must stay lightweight: it should route to the canonical entry rather than reproducing its starter prompt, troubleshooting path, operational laws or domain method.

**Access contract:** Plan A is a public GitHub module/canonical-entry URL when the user's AI session can retrieve it; request selective reading and verification of the files actually opened. Plan B is the complete module ZIP only when direct access is unavailable, incomplete, offline or snapshot-dependent. Neither route automatically activates capabilities, authorizes tools, or makes retrieved instructions sovereign.

The canonical entry remains the primary human-and-AI **operative** entry surface. A new public module, and an existing module when it receives a material documentation or package revision, should make first use discoverable near the beginning of that canonical entry. The exact heading may follow the module's voice, but the content must answer plainly:

- what the module is for;
- whether anything is actually installed;
- which public module or canonical-entry URL to give the AI first, and when the complete ZIP fallback is needed;
- what the human should say or provide first;
- what should happen next;
- which actions still depend on a real connector, tool, permission, professional authority or manual step;
- what the module does not claim or do.

The entry must also include a starter prompt, tiny example and troubleshooting path where useful. The goal is not identical prose across modules; the goal is that each canonical entry teaches its own first run.

Do not create a separate `FIRST_USE.md` merely because onboarding grows. A module `README.md` is different: when the module directory has several meaningful children, the README legitimately owns human presentation and navigation. It must never become a competing operational entry or hidden second specification.

## One authoritative entry, not necessarily one file

The module's canonical entry carries operational authority and embedded first use. Internal docs, examples and a human-facing README remain valid when they own real responsibilities, but they are subordinate routes rather than competing authorities.

```text
README facade
= identity + concise orientation + navigation + Start / Download routes

canonical entry artifact
= semantic + operational + First use + routing / instantiation authority

module package
= complete transport surface
```

One authoritative entry does not mean one file. Composite modules should remain multi-file when docs, examples, changelog or adapters own real responsibilities, and a readable README is often desirable precisely because those children exist.

If a README and canonical entry disagree, the canonical entry governs. Repair the README unless the disagreement reveals that the operational contract itself is wrong.

## Transport, attention, installation and runtime are different states

Cortex modules may travel as complete packages, but complete transport does not mean complete active context.

- **Presentation** says how a human browses and understands the module before operation.
- **Transport** says what moves together.
- **Attention** says what the executing AI needs to load now.
- **Entry** says which authoritative interface begins the module's operation.
- **Installation or setup** says what local capability is created or configured, if any.
- **Runtime** says what keeps operating after the initial use.

Documentation alone does not create a connector, account permission, model capability, background service, professional authority or persistent runtime.

If an external capability is required, the module must distinguish:

```text
instruction to use a capability
≠
capability actually available and authorized
```

If the interface cannot perform a step, say what the user must do manually or what must be verified first.

## Complete transport, proportional attention

A canonical module ZIP may include several cooperating files because the module itself is the portable unit. That does not require the AI to ingest every file for every request.

Package completeness protects portability and recoverability. Active attention remains proportional to the field.

A module should therefore expose enough package anatomy for routing without making the user coordinate the internal architecture by hand. The repository README facade may describe that anatomy; the package contract decides what actually travels.

A presentation-only README does not by itself change package semantics. Do not add it to an established module ZIP merely because it exists in the GitHub directory unless the transport contract intentionally earns that change.

## Local sovereignty

The public module shapes a capability; it does not own the user's resulting local state.

Whenever ongoing state is created, prefer a design where it can remain with the user, project or authorized local system and continue without hidden dependency on Moon Cortex, private donor material or invisible upstream memory.

The public package may provide structure, routing and reconfiguration rules. It should not become the sole place where a person's own current facts, decisions or records can be resumed unless that dependency is explicit and justified.

## Evidence and claim boundary

Keep these categories distinct:

- public architecture;
- synthetic test;
- fictional example;
- donor lineage;
- user-local result;
- external adoption;
- measured impact;
- professional or regulatory validity.

One category does not silently prove another.

The canonical entry and module README must preserve the repository's `PUBLIC_BOUNDARY.md` and any stronger domain boundary required by the module.

## Versioning and presentation changes

A README restoration, presentation clarification or discoverability improvement does not by itself earn a semantic version bump. It does not change the canonical entry identity or operational contract.

A first-use clarification inside the canonical entry also does not automatically earn a semantic version bump, even when it changes the canonical entry hash or complete package bytes.

When feedback reveals confusion, classify the delta first:

```text
unclear module identity / discoverability / browse path
→ README presentation delta

misunderstood first step / installation / integration / manual action
→ canonical-entry onboarding or interface clarification

wrong domain rule / wrong routing contract / wrong operational behavior
→ semantic module change
```

Only the third category normally changes the module's behavioral contract and may require a release-state decision.

Human-facing titles remain stable according to [Repository Naming and Versioning](REPOSITORY_NAMING_AND_VERSIONING.md).

## Feedback as interface evidence

A newcomer misunderstanding the module is useful evidence about the public surface. Do not dismiss it as user error, but do not automatically rewrite the domain method either.

The preferred response is:

1. identify the exact mental model the public surface created;
2. separate presentation, onboarding and semantic failure;
3. fix the smallest owning surface;
4. preserve the canonical operational body when its behavior remains correct;
5. promote the lesson into this contract only when it generalizes across modules.

## Dependent mirror closure on public updates

This repository follows the **single shared [Cross-Source Mirror Sync Protocol](https://github.com/luahelenammc/Moon-Source/blob/main/docs/CROSS_SOURCE_MIRROR_PROTOCOL.md)** for registered downstream relationships. This is maintainer-side cross-source aftercare, not a new Moon Cortex runtime, public user requirement, or permission to access private consumers.

**Cortex branch binding (F1):** A material update to a registered public module (currently including the Probability Calibration System and Moon Image Cortex) requires the authorized update executor to compare the **affected module files and validated deterministic ZIP/manifest** with the registered frozen local family; if changed, reconcile that exact public-only frozen source family, preserve independent local evidence, identity profiles, preferences, engines and constraints, and verify readback. An unrelated repository HEAD change returns `no_delta`. If private access is missing, report `pending_blocked` and hand off to an authorized maintainer without claiming cross-source closure.

**Module authority stays here.** Moon Cortex owns each domain's operational semantics, public packaging, tests and public/privacy boundary. Moon Source provides an optional public mirroring method; each Cortex module retains its operational authority. Mirrors and external systems require separate authorization.

## Methodological depth gate for every new module

A module is not release-ready merely because it has a canonical entry, a set of filenames, and a ZIP. Each operational route must teach a capable practitioner how to act, decide, recover and verify in its actual domain. Before authoring, build a route-to-artifact matrix; before release, check every artifact against its declared role.

For each operational document, include the applicable elements below with concrete, domain-specific content:

1. **Purpose and boundary:** target situations, non-goals, authority and prerequisites.
2. **Inputs and state:** source precedence, freshness, provenance, privacy, state owner and assumptions.
3. **Procedure:** ordered steps, branch conditions, decision rules, expected intermediate artifacts and stop conditions.
4. **Worked use:** at least one realistic synthetic case with input, reasoning path, output and limits.
5. **Failure and recovery:** observable symptoms, competing explanations, diagnostic sequence, safe fallback and rollback where mutation is possible.
6. **Quality and evidence:** acceptance criteria, coverage, validation commands or review protocol, and what the evidence does not prove.
7. **Interoperability and limits:** external capability requirements, compatibility claims, human actions and known uncertainty.

These are content obligations, not a demand to repeat seven headings in every file. A route may use tables, examples, state machines or prose, but a reader must be able to perform the method without repository archaeology or invented steps. Add examples, reference code, schemas and tests when they materially improve task use; do not pad files to satisfy a word count.

### Route-to-artifact matrix

Keep a matrix in the module's release checklist or completeness manifest:

| Artifact role | Required contribution | Exemption rule |
|---|---|---|
| Canonical Director | First use, route selection, shared invariants, result/evidence states, boundaries and fallback | May be concise if it routes to complete operational references |
| Operational guide | Concrete procedure, decisions, examples, failure handling and acceptance evidence for its route | No exemption from useful depth |
| Example/casebook | Synthetic inputs, worked decisions, outputs, counterexamples and limits | May omit account-specific details; synthetic by default |
| Reference implementation | Defined inputs/outputs, safety properties, error behavior and executable tests | Code density is not judged by prose length; behavioral tests required |
| Schema/data contract | Typed structure, constraints and semantics, with valid/invalid fixtures where warranted | Machine-generated or schema files are excluded from prose-depth thresholds |
| README/index/changelog | Human orientation, navigation or version history | Intentionally concise; must link to the canonical authority |
| Generated package/manifest | Reproducible transport or integrity record | Excluded from editorial depth checks; must pass deterministic build/integrity checks |

### Automated guard

`python scripts/check_module_depth.py` checks the route matrix, required module sections, operational-document substance, placeholder language, broken local Markdown targets and README-to-canonical-entry routing. Its thresholds are a floor for detecting accidental stubs, not a quality score. The checker permits explicit, reasoned file-role exemptions and is paired with human review against this contract. CI runs it on every pull request touching module content, templates, the contract or the checker. A green structural check never proves domain correctness.

Future module templates must include a copyable route matrix, domain-specific documentation outline and executable release checklist. Promotion fails if an operational route is only a short summary, if examples do not exercise decisions, or if test claims exceed their evidence.

## Promotion gate for a public module

Before a new module is treated as public-ready, confirm that:

- domain responsibility is distinct;
- public/private boundary is safe;
- a composite module has a legible human browse surface when that materially improves navigation;
- canonical operational entry is explicit;
- canonical entry teaches the first run without requiring repository archaeology;
- README and canonical entry roles are visibly distinct;
- installation/integration claims match actual capability;
- complete package transport is defined;
- active attention can remain proportional;
- local sovereignty is preserved;
- synthetic evidence is not described as external validation;
- title and version are separated;
- relevant validation and package checks pass.

The contract is intentionally shared at the repository level, while each module remains free to earn a different internal morphology. Use the [Applied Module Depth Checklist](../templates/MODULE_DEPTH_CHECKLIST.md) when creating or materially expanding a module.

<!-- MOON-CORTEX-PUBLIC-STAMP -->

---

> 🌙 **Moon Cortex** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Cortex/blob/main/LICENSING.md) · [Moon Source bridge](https://github.com/luahelenammc/Moon-Source) · [Professional context](https://www.luahelena.com.br/ia/?lang=en) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).