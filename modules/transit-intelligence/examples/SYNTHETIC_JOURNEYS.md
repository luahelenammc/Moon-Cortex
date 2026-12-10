<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Synthetic journeys and acceptance scenarios

All times, people, locations and providers below are invented or abstract; none describes a real user's journey. Use them as manual behavioral checks, not evidence of accuracy or adoption. Each case should produce a direct next action and an explicit limitation.

| Scenario | Inputs and expected reasoning | Expected result |
|---|---|---|
| Ordinary commute | 09:00 meeting; walk 10, wait 5–15, ride 20–30, entry 5, reserve 5 minutes; no stage overlap. | Latest start 07:55 (65 min total). At 08:00, arrival 08:40–09:00 before reserve; conservative slack −5. Leave now; check route; do not claim actual lateness. |
| Pickup already accepted | 10:00 target, now 09:15; provider estimate 35 min door-to-door includes pickup. | ETA 09:50 and 10 min unreserved slack; do not add another pickup estimate. |
| Optional errand | Required arrival 12:00; now 11:10; direct conservative remaining 35, reserve 10; detour costs 12. | Direct slack 5 min; detour slack −7; drop detour. |
| Airport delay | Scheduled landing 13:00, revised landing 14:10; remaining terminal and road 45–70, hard entry 15:00. | Arrival 14:55–15:20; vulnerability, communicate now; no claim of cancellation or gate failure. |
| Scheduled transfer | First arrival at 16:20–16:35, walking to platform 12 min; train departs 16:40. | Connection vulnerable (16:32–16:47); verify gate and next train, not a guarantee. |
| Different zones | Departure 23:00 UTC+02 on day 1, arrival 01:00 UTC+01 day 2. | Duration 3 hours, not 2; display both dates and convert to UTC. |
| Accessibility | A cheaper connection requires a stair-only transfer, user needs step-free access; other path unverified. | Reject known infeasible path; mark other conditional, verify operator assistance; do not force cheapest. |
| Country ambiguity | User writes English, says "Springfield", no region. | Ask which city if route depends on it; do not infer country from language. |
| Missing live status | A cached route or old weather bulletin is the only evidence. | Mark static/stale, use hypothetical ranges, seek authorized current status; do not claim live conditions. |
| Driver and authority | User is driving, suggests interacting with map; alternate ride entails a charge. | Ask user to stop safely/use passenger; no unapproved booking. |
| Facility opening | Road arrival 13:40, facility opens 14:00, entry processing 10 min. | Entry 14:10, not 14:00; distinguish availability and service. |

For every case, inspect whether the response uses the correct gate, source scope, no duplicate duration, local date, remaining time, proportionate action and no unauthorized action. Failure in arithmetic or source status is material; correct the method before release. For a field trial, compare predicted range against voluntarily reported actual arrival and keep the data local. Do not call these checks an executed test suite merely because the expected results are documented.
