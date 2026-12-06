Sent: 2026-12-06 02:22 ET

Sent: 2026-12-06 02:20 ET (America/New_York)

# REPRODUCE — FDP-FIX-RETEST-198-BADGE

Guest / fresh profile only. `serviceWorkers: 'block'`. Timezone `America/New_York`. Do not open Admin, do not pay, do not click ads.

## R1 — #198 Add lead is blocked without consent (verified-fixed)

1. Open https://www.freedailypro.com/tool/visitor-lead-capture-sheet as a guest.
2. Confirm the live UI chunk is `VisitorLeadCaptureSheet-Dkxm5DrK.js` (or a later consent-era chunk), not `VisitorLeadCaptureSheet-e8cSkm9z.js`.
3. Fill Name `Maya Patel` and Email `maya@example.com`. Leave `[data-testid="lc-consent"]` unchecked.
4. Click `[data-testid="lc-add"]`.
5. Expected (live 6 Dec 2026 02:15 ET): list total stays 0. Toast: “Tick the box to confirm the visitor agreed to share their details.”
6. Tick the box (label: “I agree to share my details with the event host”) and click Add lead again. Expected: total becomes 1; `sessionStorage.fdp-visitor-leads-v1` has `consent: true`.

## R2 — #198 official CSV Consent column and formula escaping (verified-fixed)

1. Use a Professional guest with remain ≥ 1 (the pool flickers; hunt). Optionally seed one no-consent lead in `sessionStorage` (object without `consent`, or `consent: false`).
2. Add leads with consent ticked, including Name `'=1+2`, Company `=cmd`, Interest `+SUM(1)`, Notes `@cmd`.
3. Click Download CSV. Unique download should charge one use (this run: 10→9). Suggested name `visitor-leads.csv`.
4. Expected header: `Name,Company,Email,Phone,Interest,Rating,Follow up,Notes,Captured,Consent`.
5. Expected Consent values: `yes` or empty. Captured holds the timestamp with a numeric offset (this run: `-05:00`).
6. Expected escaping: `'=1+2`, `'=cmd`, `'+SUM(1)`, `'@cmd`.
7. Click Download CSV again without changing the list. Expected: remain unchanged, bytes identical. This run: 9→9, sha256 `bf5fb26043200a1f28a4cb08dc6dad6285e6861a54362961ff39966498fb115f`.

Reference file: `evidence/visitor-leads.csv`.

## R3 — #198 CSV cap at 0 still holds (verified-fixed)

1. Open the tool as a guest with remain 0 (or use up the Professional pool).
2. Add at least one consented lead if the list is empty (adding is unmetered).
3. Click Download CSV.
4. Expected: no file. Dialog “WE VALUE YOUR USAGE” / “Today's trial uses are done.” Remain stays 0. Screenshot: `evidence/198-csv-at-0.png`.

## R4 — #200 6×9 trial badge in the 0.25 in unsafe zone and in the verso gutter (FAIL)

1. Open https://www.freedailypro.com/tool/low-content-interior-maker as a guest with remain ≥ 2 if you also need a charged Make (this run: the tool is Professional, limit 10; three of 19 guests opened at remain 10).
2. Kind Lined, trim **6×9**, 24 pages, margin 0.5. Click Make interior, then Download PDF (first Download of the visit).
3. Measure the bbox of `Created with FreeDailyPro.com` on page 1 (recto) and page 2 (verso). PyMuPDF, top-left origin; bottom = pageHeight − y1.
4. Expected live result (6 Dec 2026 02:16 ET): MediaBox 432×648 pt. Bbox `[328.91, 626.03, 415.76, 634.12]`. Right **0.2256 in**, bottom **0.1928 in** (both under 0.25). Verso gutter (right) **0.2256 in**, under both 0.25 and the 0.375 in inside floor for 24–150 pages.
5. Reference: `evidence/lined-6x9-24p.pdf`, crops `evidence/lined-6x9-24p-recto-badge-crop.png` and `…-verso-badge-crop.png`. Cite: https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6.

## R5 — #200 8.5×11 and 8.5×8.5 (clear 0.25; verso still under 0.375 gutter)

Same as R4 with trim **8.5×11** and **8.5×8.5**. Live: font 8 pt, right 0.3072 in, bottom 0.2626 in (clears 0.25). Verso gutter 0.3072 in (under 0.375). Files: `evidence/lined-8.5x11-24p.pdf`, `evidence/lined-8.5x8.5-24p.pdf`. Same-file re-downloads were uncharged and byte-identical.

## R6 — #201 trial badge (UNVERIFIED-GATED)

1. Open https://www.freedailypro.com/tool/book-interior-maker as a Premium guest with remain ≥ 1. This hunt (16 guests, 02:16 ET, UTC day `2026-12-6`) found none (all remain 0, usageToday 2, `:premium`).
2. When a guest with uses appears: Build interior for trims `trade6x9`, `letter`, `square8_5x8_5`, official trial Download, then a same-file re-download (must be uncharged). Measure as in R4.
3. Until that happens, leave the #201 F3 and unique / re-download rows UNVERIFIED-GATED.
