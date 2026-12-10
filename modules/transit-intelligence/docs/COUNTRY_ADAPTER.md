<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Country and region adaptation

The adapter is a just-in-time context contract, not a static world encyclopedia. A user's home country, current country, destination country and transit jurisdictions can differ. Bind each stage to country/territory, region, city/network and provider. Border crossings can change time zone, language, currency, legal constraints, carrier authority and available mobility modes. Use country as a starting key, not the unit of truth: local road authorities and operators often own the actual decision.

## Resolve and verify

1. Determine relevant jurisdictions from the requested journey, confirmed city/airport/station and dates. Resolve ambiguous place names by asking or authorized location; never assume Brazil, the US or any default country. If no location is necessary for a generic answer, keep the adapter unbound. Use explicit IANA zones and UTC instants; distinguish airport codes from city names and local dates from the user's home clock.
2. Determine local transport ecology: roads, official taxi ranks, ride-hail services, public transport networks, intercity rail/bus, ferries, domestic/international flights, walking/cycling and accessibility. Check actual operating area and service hours; apps, payment, ticketing, smartphone connectivity and luggage compatibility vary by city. Ask which modes the user can or wants to use rather than imposing a private car.
3. Resolve relevant temporal conditions: local holidays, weekday schedules, commuting peaks, school terms, seasonal hazards, strikes, roadworks, planned events, last services, border queues and operating hours. A general observation about a country is not an ETA. Check the authoritative source for the specific corridor and time.
4. Verify binding rules only when needed: operator check-in/boarding gates, fares and tickets, driving side/license and restrictions, congestion/low-emission zones, pickup areas, tolls, accessibility rules, visa/transit and border requirements. Use official government or operator sources and current effective dates; do not infer entry eligibility from nationality or tell a traveler to circumvent controls. Escalate uncertain regulated questions to qualified authorities.
5. Normalize outputs: user's language, local and destination time with explicit dates/zones, chosen units, local currency with optional dated exchange conversion, local scripts/address formats and relevant station names. Keep the original source terms when translation could confuse navigation. Provide verified local emergency or assistance channels only if relevant; no universal emergency number.
6. Record source provenance, retrieval time, validity, geography, status, supported scope, conflict and fallback. Prefer local-language authoritative sources when necessary. If live coverage is missing, use a schedule or user-provided estimate with disclosed uncertainty, widen the planning range, and provide the source/manual step needed to resolve it. Do not pretend an entire country is supported because one map result worked.

## Minimal adapter record (user-local)

| Field | Meaning |
|---|---|
| jurisdiction | country/territory + region/city/network per leg |
| local_time | IANA zone, local timestamp/date, UTC instant; ambiguity flag |
| mode_catalog | viable modes/providers, availability evidence, exclusions |
| constraints | actual gates, access rules, cost/payment, accessibility and weather conditions |
| source_registry | source/authority, checked_at, effective period, scope, confidence |
| fallback | alternate mode/channel, contact owner, manual verification |
| review | event expiry, unknowns, next check |

Maintain multiple concurrent records for cross-border journeys. Retain only non-sensitive generic knowledge in public docs; precise location, individual schedule and provider accounts remain private. Do not share location across providers without need/authority. Cache durable institutional facts separately from live events; invalidate at expiry or material changes. Avoid blanket time-to-live guarantees: a live incident may expire faster than a timetable, and a rule may have a published future effective date.

## Worked adapter and recovery

A hypothetical traveler lives in country A, connects in country B and takes a train in country C. Use three jurisdiction bindings even if the user writes in Portuguese. The airline controls the boarding cutoff in B; the railway controls departure and ticket eligibility in C; the immigration authority controls border rules. Normalize both local times to UTC before subtracting connection durations. If a rail schedule is found but a station accessibility route is not, label rail conditional, request or verify the accessible path and retain a taxi/assistance alternative if locally verified. No country template can fill those unknowns.

A city with no verified ride-hail coverage should not yield a fabricated ride quote; find regulated taxi, public transport or other supported means. A user with intermittent connectivity may need offline tickets/maps and a manual meeting point rather than a live dashboard. If two sources disagree, preserve the conflict, check the source that owns that field, and choose a conservative action until resolved. Acceptance: the chosen mode exists for the place/time, constraints have appropriate source authority, times are correctly localized, and missing fields are visible. No claim of universal country coverage or live integration.
