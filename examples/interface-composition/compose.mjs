// SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
// SPDX-License-Identifier: CC-BY-4.0

export const fixtures = Object.freeze({
  finance: Object.freeze({
    id: "finance",
    label: "Financial record comparison",
    evidenceLabel: "Fictional values provided by this local example",
    statementCents: 12840,
    localRecordCents: 11840,
    currency: "USD",
  }),
  probability: Object.freeze({
    id: "probability",
    label: "Evidence-limited event review",
    evidenceLabel: "Synthetic fixture; no current event source was supplied",
    resolutionCriteria: null,
    currentSource: null,
  }),
});

function formatMoney(cents, currency) {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency,
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(cents / 100);
}

function financeView(view) {
  const fixture = fixtures.finance;
  const difference = fixture.localRecordCents - fixture.statementCents;
  const status = difference === 0 ? "Values match" : "Needs review";
  const absoluteDifference = formatMoney(Math.abs(difference), fixture.currency);
  if (view === "comparison") {
    return {
      kind: "Comparison view",
      title: fixture.label,
      status,
      summary: difference === 0
        ? "The fictional local record matches the fictional statement amount."
        : `The local record is ${absoluteDifference} below the synthetic statement amount. Keep the difference open until its source is checked.`,
      facts: [
        ["Synthetic statement amount", formatMoney(fixture.statementCents, fixture.currency)],
        ["Synthetic local record", formatMoney(fixture.localRecordCents, fixture.currency)],
        ["Derived difference", formatMoney(difference, fixture.currency)],
      ],
      next: difference === 0
        ? "Confirm the supporting source before closing the item."
        : "Compare the source line or receipt before marking this item reconciled.",
      evidence: fixture.evidenceLabel,
    };
  }
  return {
    kind: "Next-step handoff",
    title: "Review the unmatched record",
    status,
    summary: difference === 0
      ? "The fictional values match; the supporting source still needs a human readback."
      : `A ${absoluteDifference} difference remains between the two fictional values.`,
    facts: [
      ["Statement amount", formatMoney(fixture.statementCents, fixture.currency)],
      ["Local record", formatMoney(fixture.localRecordCents, fixture.currency)],
      ["Difference to review", formatMoney(difference, fixture.currency)],
    ],
    next: "Open the source line or receipt, verify the match, then decide locally whether to mark it reconciled.",
    evidence: fixture.evidenceLabel,
  };
}

function probabilityView(view) {
  const fixture = fixtures.probability;
  const isComparison = view === "comparison";
  return {
    kind: isComparison ? "Evidence comparison" : "Next-step handoff",
    title: fixture.label,
    status: "Not estimable",
    summary: isComparison
      ? "This fixture has no current source or resolution criteria, so it does not support a probability estimate."
      : "Do not assign a probability from this fixture. The event cannot yet be checked against a current source or clear resolution criteria.",
    facts: [
      ["Current source", fixture.currentSource ?? "Not supplied"],
      ["Resolution criteria", fixture.resolutionCriteria ?? "Not defined"],
      ["Quantified estimate", "Not assigned"],
    ],
    next: "Define what would resolve the event and provide a dated source before reassessing.",
    evidence: fixture.evidenceLabel,
  };
}

export function composeProjection(caseId, view) {
  if (!Object.hasOwn(fixtures, caseId)) throw new RangeError(`Unknown synthetic case: ${caseId}`);
  if (view !== "comparison" && view !== "handoff") throw new RangeError(`Unknown reading view: ${view}`);
  return caseId === "finance" ? financeView(view) : probabilityView(view);
}
