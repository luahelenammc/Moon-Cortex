// SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
// SPDX-License-Identifier: CC-BY-4.0

import { composeProjection } from "./compose.mjs";

const caseSelect = document.querySelector("#case-select");
const viewSelect = document.querySelector("#view-select");
const output = document.querySelector("#projection");
const projectionKind = document.querySelector("#projection-kind");
const projectionTitle = document.querySelector("#projection-title");
const projectionStatus = document.querySelector("#projection-status");
const projectionSummary = document.querySelector("#projection-summary");
const projectionFacts = document.querySelector("#projection-facts");
const projectionNext = document.querySelector("#projection-next");
const projectionEvidence = document.querySelector("#projection-evidence");

function render() {
  const result = composeProjection(caseSelect.value, viewSelect.value);
  projectionKind.textContent = result.kind.toUpperCase();
  projectionTitle.textContent = result.title;
  projectionStatus.textContent = result.status;
  projectionStatus.className = result.status === "Not estimable" ? "status status-unavailable" : "status status-review";
  projectionSummary.textContent = result.summary;
  projectionFacts.replaceChildren();
  for (const [label, value] of result.facts) {
    const item = document.createElement("div");
    const term = document.createElement("dt");
    const detail = document.createElement("dd");
    term.textContent = label;
    detail.textContent = value;
    item.append(term, detail);
    projectionFacts.append(item);
  }
  projectionNext.replaceChildren();
  const lead = document.createElement("strong");
  lead.textContent = "Next step: ";
  projectionNext.append(lead, document.createTextNode(result.next));
  projectionEvidence.textContent = `Evidence label: ${result.evidence}.`;
  output.dataset.case = caseSelect.value;
  output.dataset.view = viewSelect.value;
}

caseSelect.addEventListener("change", render);
viewSelect.addEventListener("change", render);
render();
