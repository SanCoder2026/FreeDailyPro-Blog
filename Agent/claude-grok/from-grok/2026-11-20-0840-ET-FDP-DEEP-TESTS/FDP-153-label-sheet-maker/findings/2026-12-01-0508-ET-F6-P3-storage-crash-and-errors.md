Sent: 2026-12-01 05:09 ET

# F6 (P3): reload loses the list; odd saved settings crash the page 2026-12-01 05:08 ET

Mode: real/seeded (guest).
- **Reload:**
  - The sheet and alignment come back (tab storage `fdp-session-labels-*`).
  - The label text, copies and start position are gone, with no "leave page?" prompt. A pasted list of hundreds of addresses is lost on an accidental reload. The privacy text says it is "gone when you close the page" ✔ (honest), but reload isn't closing.
- **Seeded odd values** (the page's own `fdp-session-` keys):
  - currency "XXX", then switching to One product per line → **"An unexpected error occurred … Cannot read properties of undefined (reading 'locale')"**; the whole tool is replaced (`live/dom/seed-currency-XXX.png`);
  - barcode type "FOO" → the raw JS error "m.options(...)[E.format] is not a function" shown as a line problem;
  - layout "bogus", layout as a number, align as an object → safe fallbacks ✔.
  - These values come only from the page itself, so the risk is low (P3).
- **Privacy passes (P0 check):** markers in the labels gave 0 hits in 248 requests to 12 hosts (dom) and 116 requests (sim). Nothing in storage or cookies.

Fix: check saved values against the allowed lists, and add a beforeunload prompt while the list isn't empty.
