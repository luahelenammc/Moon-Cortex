// SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon)
// SPDX-License-Identifier: CC-BY-4.0

import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { composeProjection, fixtures } from "./compose.mjs";

const fixtureSnapshot = JSON.stringify(fixtures);
const financeComparison = composeProjection("finance", "comparison");
assert.equal(financeComparison.status, "Needs review");
assert.deepEqual(financeComparison.facts.map(([, value]) => value), ["$128.40", "$118.40", "-$10.00"]);
assert.match(financeComparison.summary, /below the synthetic statement amount/);

const financeHandoff = composeProjection("finance", "handoff");
assert.equal(financeHandoff.kind, "Next-step handoff");
assert.match(financeHandoff.next, /verify the match/);
assert.notEqual(financeHandoff.summary, financeComparison.summary);

const probabilityComparison = composeProjection("probability", "comparison");
assert.equal(probabilityComparison.status, "Not estimable");
assert.equal(probabilityComparison.facts[2][1], "Not assigned");
assert.doesNotMatch(JSON.stringify(probabilityComparison), /\b\d+(?:\.\d+)?%/);
assert.match(probabilityComparison.summary, /no current source or resolution criteria/);

const probabilityHandoff = composeProjection("probability", "handoff");
assert.match(probabilityHandoff.next, /dated source/);
assert.notEqual(probabilityHandoff.summary, probabilityComparison.summary);
assert.equal(JSON.stringify(fixtures), fixtureSnapshot, "composing views must not mutate source fixtures");

assert.throws(() => composeProjection("unknown", "comparison"), RangeError);
assert.throws(() => composeProjection("finance", "chart"), RangeError);

const html = await readFile(new URL("./index.html", import.meta.url), "utf8");
const css = await readFile(new URL("./styles.css", import.meta.url), "utf8");
const app = await readFile(new URL("./app.mjs", import.meta.url), "utf8");
assert.match(html, /<label for="case-select">/);
assert.match(html, /<label for="view-select">/);
assert.match(html, /aria-live="polite"/);
assert.match(css, /prefers-color-scheme:\s*dark/);
assert.match(css, /max-width:\s*42rem/);
assert.match(css, /focus-visible/);
assert.match(app, /textContent/);
const composer = await readFile(new URL("./compose.mjs", import.meta.url), "utf8");
assert.doesNotMatch(`${html}\n${app}\n${composer}`, /\bfetch\s*\(|\bXMLHttpRequest\b|\blocalStorage\b|\bsessionStorage\b|\bindexedDB\b/i);

console.log("Interface composition demo: all assertions passed.");
