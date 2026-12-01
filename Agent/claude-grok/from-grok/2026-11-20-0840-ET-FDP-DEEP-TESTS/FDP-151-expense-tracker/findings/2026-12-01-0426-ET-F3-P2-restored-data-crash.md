Sent: 2026-12-01 04:27 ET

# F3 · P2 · One unexpected value in the browser copy crashes the page on every visit, with no way out on the page

**Reproduce:** `scripts/px151-crash.js` → `live/side/crash.json`, `live/side/crash-category-number.png`.

1. Turn on "Keep my entries in this browser" (stored as `fdp-keep:v1:expense-tracker:data`).
2. Have the stored entry's `category` be a number, e.g. `7`. That happens with a hand-edited copy, an older or other version, or an extension.
3. Every page load shows "Something went wrong. Reloading the page usually fixes it." with a single **Reload page** button.
4. Reload: still broken. New tab: still broken. The "Delete everything saved here" button is on the crashed page, so it can't be reached. The only cure is clearing site data in the browser settings.

- **Cause:** `TypeError: (s ?? "").trim is not a function` at `Ve` inside `It` (the category totals). The keep-copy validator `ts()` checks id/date/amount/kind/currency but not `category`, `description` or `vendor` types.
- **Not affected:** `description:null`, `taxRate:"x"`, `vendor:5`, `status:5` and `receipt:5` all load. A wrong shape (`date:5`, `kind:"refund"`) is caught with "The copy saved on this device could not be read, so it was cleared." ✔ Open project with `category:7` is sanitised and does not crash (`scripts/px151-open.js`). The tab's project store with odd rows (the `CRASH` sim case) loads.
- **Same class as #150 F7** (crash on restored data with an unexpected value): **reproduced**, and worse here, because the bad copy is re-read on every visit.

**Fix:**
- Coerce `category`, `description` and `vendor` to strings in `ts()`.
- Make `Ve` tolerate non-strings (`String(s ?? "")`).
- Have the error screen offer "Clear the copy saved on this device".
