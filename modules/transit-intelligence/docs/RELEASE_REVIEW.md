<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Candidate review and route coverage

Version 0.1.0-pre.1 candidate. The public package carries generic planning doctrine and synthetic fixtures. No personal travel history, data feeds or secrets belong in it. The canonical entry is [Transit Director](../TRANSIT_DIRECTOR.md); the human browse surface is [README](../README.md).

| Route | Operational guide | Acceptance example / recovery |
|---|---|---|
| Routine commute and errands | Director sections 1, 2 and 4 | Ordinary commute; remove optional errand when reserve fails; only learn from comparable local observations |
| Critical or multimodal trip | Director sections 1–3 | Scheduled transfer and facility opening; verify hard gate and downstream access |
| Disruption | Director sections 2–3 | Airport delay and accepted pickup; recompute remaining stages without double counting |
| Destination adaptation | Country adapter | Different zones and ambiguous country; verify specific local authority, keep unknowns visible |
| Cost, accessibility and restricted modes | Director sections 1 and 3, Country adapter | Accessibility case; reject infeasible mode and verify alternatives |
| Local state and privacy | Director sections 4–5 | Missing current data, user driving and authority; retain minimum, do not act externally |

[Worked cases](../examples/SYNTHETIC_JOURNEYS.md) define manual expected outcomes. The review should exercise those cases and challenge source precedence, time-zone ambiguity, scope overlap, and transfer dependencies. Verify module-depth, repository package and link checks; check the ZIP contains every module file and matches the branch. Review repository packaging/skill generation conventions and active module registry before release. Independent human review, CI and measured field performance are not established by this candidate. Do not mark active, merge or advertise current global coverage merely because the draft exists.
