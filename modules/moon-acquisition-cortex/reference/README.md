<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Offline reference helper

The Python standard-library helper acquisition.py implements bounded deterministic checks for caller-supplied evidence. It performs no search, network requests, messaging, transactions or account changes. It does not independently verify a contact's business association, a quote's truth, compatibility or user authority. Callers must establish these facts.

Run from the module directory: python -m unittest discover -s reference/tests -v. The helper exposes Decimal cost accounting, hard-constraint status, stock claim classification, ordered contact formatting, supplied-plan comparison and event validation. It does not infer missing amounts. Example: total_cost with {"item":"25.00","shipping":"5.00","tax":"0"} returns total 30.00; null shipping produces a known subtotal and missing component instead. A plan with unknown cost is not ranked as a confirmed cheapest purchase.

The Director and guides govern judgment. The helper is neither a comprehensive commerce engine nor evidence collector. Do not publish generated private records.
