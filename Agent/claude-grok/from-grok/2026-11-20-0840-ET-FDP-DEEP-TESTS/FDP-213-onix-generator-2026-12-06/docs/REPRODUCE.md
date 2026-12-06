Sent: 2026-12-06 04:20 ET (America/New_York)

# FDP-213 reproduce steps — ONIX Metadata Generator

Guest only. Open https://www.freedailypro.com/tool/onix-generator in a fresh profile with service workers blocked. Do not complete payment, do not use Admin, do not click ads.

## P1 — 979-0 ISMN accepted as ISBN-13

1. Enter a valid title, contributor name, publisher, and publication date (for example Harbor Falls, A. Writer, Harbor Press, 2026-03-15).
2. In ISBN-13 paste `9790123456785` (979-0, check digit 5).
3. Observe: the checks panel says “The required fields are valid.” The preview builds an `<ONIXMessage release="3.0">` with `<ProductIDType>15</ProductIDType>` and the same value under type 03.
4. Expected after the fix: an error that this is not an ISBN-13 (official Issue 75 list 5: 978 or 9791–9799). Optionally offer ProductIDType 25 (ISMN-13) only if music-number support is in scope. Do not emit type 15 for 9790.
5. Contrast (already correct): `5012345678900` must still be rejected (“starts with 978 or 979” or tighter wording). `9781402894620` must still say the last digit should be 6. `978-1-4028-9462-6` must still be accepted.

Evidence: `evidence/isbn-9790-with-form.png`, `official/sample-9790-ismn-as-isbn.xml` (XSD-PASS, sha256 `e5bd0aee3225aaa3d5009cbe68e98fcf133715909c44e7bdf3a78e9e9629d64a`), `cites/editeur-list5-productid.html`.

## P1 — Ctrl+P at 0 and $1 print-guard

1. Open the tool when the strip reads “Trial: 2 uses/day · 0 remaining today” (or exhaust the Premium pool). Confirm `usage.check` returns `allowed: false`, `limit: 2`, `tier: "premium"`.
2. Fill enough of the form that the preview is visible (reading the preview does not need a use).
3. Click **Download .xml** and **Copy XML**. Expected (already true): cap dialog, 2 Premium trial uses, Day Pass $3, monthly $9.99, no file and no clipboard copy of the feed.
4. Press Ctrl+P (or Cmd+P). Current: no cap dialog. Print preview / Playwright `page.pdf` shows only “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.”
5. Expected: the same cap dialog as Copy / Download; any print-guard string on a Premium tool must quote **$3**, not $1.

Evidence: `evidence/download.png`, `evidence/copy-xml.png`, `evidence/ctrl-p.png`, `official/playwright-print-css-layout.pdf` (sha256 `5e0d0335f39ce853448773054859b063e26b16904e6f492e6e26835dba40989a`), `analysis/print-guard-snippet.txt`, `now/desktop-1-usage.json`.

## Schema retest (happy path)

1. Build Harbor Falls: title Harbor Falls, ISBN `978-1-4028-9462-6`, publisher Harbor Press, date 2026-03-15, contributor A. Writer / Writer, A., pages 320, long description, BISAC FIC027020, price 14.99 USD type 01.
2. The unmetered preview (and, when remain ≥ 1, the Download .xml bytes) must validate with 0 errors against ONIX 3.0 Revision 8 reference XSD + Codelists Issue 75. This pack’s copies are in `xsd/xsd3.0/`. On this box `xmllint` was not available; lxml `XMLSchema` (libxml2) was used. Official user download was GATED in this run.
3. Re-check escaping, CJK, two prices, two contributors with the samples in `official/` and `scripts/analyze-offline.mjs`.

## Charging retest when remain ≥ 1

1. Generate the preview (unmetered).
2. Download .xml once — this may take one use if no use has been taken yet in the visit; a Download after a use already taken for Copy in the same visit must be unmetered (intended).
3. Download the same file again in that visit — a second charge is a bug.
4. Do not treat “Download after Generate in the same visit is unmetered” as a regression.
