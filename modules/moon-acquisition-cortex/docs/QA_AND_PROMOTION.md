<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# QA and promotion contract

## Route-to-artifact matrix

| Route | Owning artifact | Acceptance |
|---|---|---|
| Intent and routing | [Director](../ACQUISITION_DIRECTOR.md) | First use, scope, stop and permission |
| Product fit | [Product discovery](PRODUCT_DISCOVERY.md) | Exact variant, substitution, hard/unknown gate |
| Local/online seller | [Supplier intelligence](SUPPLIER_INTELLIGENCE.md) | Identity, branch, hours, review scope, contacts |
| Comparison and basket | [Ranking and baskets](RANKING_AND_BASKETS.md) | Known vs unknown costs, split and pickup |
| Action | [Human action](HUMAN_ACTION.md) | Order, dedup, separate inquiry, fallback |
| State | [Evidence and state](EVIDENCE_AND_STATE.md) | Claim ceiling, transitions, user ownership |
| Recovery | [Failure and boundaries](FAILURE_AND_BOUNDARIES.md) | Conflicts, tool limits, authority |
| Worked use | [Casebook](../examples/CASEBOOK.md) | Synthetic inputs, decisions and counterexamples |
| Mechanical validation | [Reference helper](../reference/README.md) | Executable offline tests |
| Exchange | [Schema](../schemas/acquisition-record.schema.json) | Typed state and observations |

README and CHANGELOG are navigation/history; schema and code are machine contracts; ZIP and manifest are generated integrity records. Director is sole canonical entry.

## Validation

Run python -m unittest discover -s modules/moon-acquisition-cortex/reference/tests -v from root, or use repository test discovery. Run module-depth, editorial/privacy, version, link, distribution and existing regression checks. Build the module ZIP deterministically and compare bytes; check skill package with shared builder. Verify source, package hashes and registered routes. A failure in another module must not be silently repaired outside scope.

Reference tests cover mechanical checks only: decimal costs, hard statuses, inventory claim classes, selected contact formatting, basket comparison and event progression. They do not prove search quality, review accuracy, live stock, seller legitimacy, route feasibility or fulfillment. Casebook is synthetic.

## Review and promotion

Reconstruct each case without inventing a step. Review actual operational depth, privacy, source authority, user control and permission boundaries. Check both portable payloads against canonical sources, and verify no real private case details or contacts. Document observed CI results, blockers and claim limits. A queued or absent check is not a pass. A branch or PR is not a merged release. Only promote when relevant checks and human review pass; any downstream mirror requires separate authority and readback.
