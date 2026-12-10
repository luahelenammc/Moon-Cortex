<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Acquisition evidence and user-owned state

## Separate records and claims

A brief describes purpose and constraints without unnecessary private details. Product identity describes a variant and fit. Supplier identifies branch or merchant, hours and contact. Offer relates supplier, product, quantity, condition and price components. Plan selects offers under constraints. Decision/receipt records actual events. A universal product score cannot replace these independent facts.

An observation has source, observed-at time, scope, assertion and limitations. Record user-supplied evidence as such; screenshots establish only visible facts. Conflicting observations coexist until resolved, and expiry changes operational relevance without erasing history.

| Evidence | Supports | Does not support |
|---|---|---|
| Category fit | Lead for inquiry | Exact inventory |
| Chain catalogue | Variant sold by chain somewhere | Branch stock |
| Branch listing | Listed at observation | Current quantity or successful pickup |
| Seller confirmation | Reported stock or quote under conditions | Reservation or transaction |
| Reservation receipt | Hold and expiry | Payment or collection |
| Purchase receipt/user confirmation | Documented or reported transaction | Product performance or satisfaction |

Price classes are benchmark, advertised, quoted and paid. Promotion requires new evidence. No universal freshness window: a pickup today needs more immediate revalidation than a stable manufacturer dimension. Explicit quote and reservation expiry governs.

## Lifecycle and ownership

Desired is initial. Selected is chosen for action. Contacted requires outreach evidence. Quoted requires actual amount and terms. Reserved requires affirmative hold. Acquired requires receipt or explicit user confirmation. Discarded is intentional with reason. Direct purchase may skip contact or reservation, not acquisition evidence. Reopen failed or expired leads rather than silently upgrading state. A return/refund is a new financial event, not deletion of the prior acquisition.

Persist only with authority in the user's private environment. Stable IDs, dated observations and minimal updates support resumption. Preserve prior evidence, distinguish plans from receipts and read back any writes. Avoid credentials, payment details, chat dumps and real contact lists in public artifacts. Financial commitments route to the relevant financial system only when authorized.

The [record schema](../schemas/acquisition-record.schema.json) is a minimal exchange contract. It represents requirements, observations and events; local systems may extend it with variant, supplier, offer and plan relations. Missing money is null, not zero; keep currency consistent.

## Worked example and recovery

Fictional seller offers a hold until noon, no payment. Record quote and reserved only if evidence supports both. At 12:01 it expires unless reconfirmed; reopen the decision. The user later says they paid 40 elsewhere: record user-reported acquisition at that actual seller; do not claim receipt verification. If private storage is unavailable, return a small handoff with current facts and open loops. Acceptance: every state transition has evidence, price class is accurate, and no unapproved persistence is claimed.
