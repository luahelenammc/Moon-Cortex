<!-- SPDX-FileCopyrightText: 2026 Lua Helena Moon Martins Cardoso (Moon) -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Interface composition · local example

This small, dependency-free page demonstrates two synthetic Moon Cortex cases: a financial record comparison and an evidence-limited probability review. It rearranges labeled facts into a comparison or a next-step handoff. It is a reference specimen, not a sixth module or a hosted product.

## Run locally

From the repository root, start Python's static file server:

```sh
python3 -m http.server 8000
```

Open `http://127.0.0.1:8000/examples/interface-composition/` in a browser. Stop the server with `Ctrl+C` when finished.

The page uses only its local files. It makes no network requests, stores no data, and has no write authority. Its samples are fictional, not personal records. Use a real module's canonical entry for domain work; this page is not a financial reconciliation tool or a forecasting service.

## Verify the deterministic logic

No dependencies are required:

```sh
node examples/interface-composition/test.mjs
```

The test validates derived amounts, the “not estimable” case, unchanged source fixtures, the two actual view modes, and static guards for labels, responsive styling, and the absence of persistence or network APIs. It does not replace manual browser or screen-reader review.

Files: [`index.html`](index.html) · [`styles.css`](styles.css) · [`app.mjs`](app.mjs) · [`compose.mjs`](compose.mjs) · [`test.mjs`](test.mjs).
