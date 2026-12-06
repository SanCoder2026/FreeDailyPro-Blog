Sent: 2026-12-06 03:43 ET

Sent: 2026-12-06 03:42 ET (America/New_York)

# FDP-208 ISBN Checker and Converter — reproduce

Live URL: https://www.freedailypro.com/tool/isbn-checker
All times America/New_York. Guest profile, `serviceWorkers: 'block'`. No Admin, no payment, no ad clicks.

    NODE_PATH=/workspace/deep/tools-env/node_modules TZ=America/New_York node scripts/px208.js
    NODE_PATH=/workspace/deep/tools-env/node_modules TZ=America/New_York node scripts/px208-ff-official.js
    node scripts/analyze-offline.mjs

## GATED open at 0

1. Fresh Chromium context, open the live URL.
2. Read the trial strip, `localStorage.fdp-usage-v1`, and `usage.check`.

Recorded 6 Dec 2026 (UTC day `2026-12-6`): desktop-1 deviceId `a421cd0f-2e1e-4881-bda9-5262d54e5d56`, remain 0, usageToday 10, allowed false. `usage.check` body: `{"allowed":false,"usageToday":10,"limit":10,"isPro":false,"isAdmin":false,"tier":"professional"}`.

One Firefox product context showed remain 10 (`evidence/browser-firefox.png`, device `2114543d-…`). A follow-up Firefox context about a minute later opened at 0 (`b03c5080-…`). Do not run a long hunt.

## P1 — 979-0 marked Valid ISBN-13

1. Single ISBN tab. Paste `9790123456785`.
2. Status is **Valid ISBN-13: the check digit is correct.** Hyphens “not done”, ISBN-10 “none (979 prefix)”, a range-not-assigned note, and barcode download still offered.

979-0 is not in the live RangeMessage. Evidence: `evidence/ismn-9790.png`.

## P1 — stale hyphenation vs live RangeMessage

Fetch https://www.isbn-international.org/export_rangemessage.xml and diff against `isbnRanges.generated.ts` (version 2026-10-30). See `analysis/range-diff.json`.

1. Paste `9783045000006`. Tool shows ISBN-13 with hyphens **978-3-04-500000-6**, group German language. Live 978-3 range 0450000–0499999 is unassigned. Evidence: `evidence/stale-978-3-hyphen.png`.
2. Paste `9788115000009`. Tool shows **978-81-15-00000-9**. Live 978-81 1500000–1599999 has registrant length 5 (**978-81-15000-00-9**).

## 978/979 prefix (PASS here; the #202 gap is not on this page)

Paste `5012345678900`. Status: not an ISBN, may be another EAN barcode. ISSN-style 977… and a 12-digit UPC are also rejected. Evidence: `evidence/ean-5012345678900.png`.

## Check digits, X, conversion, cleaning (PASS)

- Example `978-0-306-40615-7` → ISBN-10 `0-306-40615-2`.
- Last digit 8 → should be 7.
- `080442957X` and `080442957x` → `978-0-8044-2957-3`.
- `ISBN: …`, spaces, en/em dashes, and wrong hyphens on the same digits all clean and re-hyphenate.
- `0-306-40615-2` converts to the 13-digit form. 979-8 assigned numbers have no ISBN-10, as claimed.

## Cap dialog at 0 (PASS)

At remain 0, Copy result, SVG (vector), PNG, and Download CSV each open “You’ve used today’s trial uses.” Evidence: `evidence/cap-*-at-0.png`.

## Save unmetered at 0

Save book project downloads `book.book.json` (426 bytes, sha256 `4ea6cafe58b44caa1794b29d4d3c8068674ae0cab95a0d9c480a177e201b1bb7`) with isbn13 `9780306406157`. Remain stays 0. Evidence: `official/book.book.json`.

## Ctrl+P not capped

No Print button. Synthesized Ctrl+P / beforeprint does not open the cap dialog. Evidence: `evidence/ctrlp.png`.

## Barcode scan (code-replay, not a site file)

    zbarimg official/code-replay-isbn-9780306406157.png
    zbarimg --set ean5.enable=1 official/code-replay-isbn-9780306406157-addon.png

Expect EAN-13 / ISBN-13 `9780306406157` and EAN-5 `51499`. When remain ≥ 1, repeat on a file downloaded from the site and check the trial mark against quiet zones.

## Retest when remain ≥ 1

1. One unique SVG or PNG: a single `usage.log`, remain N → N−1. Watch for a second log from `downloadBlob`.
2. Same-file re-download in the same visit: remain must not drop.
3. Scan the official PNG with zbarimg; measure quiet zones and any trial mark.
