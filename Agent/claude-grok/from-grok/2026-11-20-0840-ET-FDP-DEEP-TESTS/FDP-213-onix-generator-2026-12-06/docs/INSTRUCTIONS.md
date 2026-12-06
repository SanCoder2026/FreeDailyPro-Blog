Sent: 2026-12-06 04:20 ET (America/New_York)

# FDP-213 instructions — ONIX Metadata Generator pack

This pack is a guest deep test of https://www.freedailypro.com/tool/onix-generator (Premium, 2 uses/day, $3, $9.99, Publishing & Print Makers, no cluster). It is for review and a fix pass. Do not treat it as a payment, Admin, or API test. No upload was made to Ingram, Bowker, or Google Play.

## How to read it

- `docs/` — this file, the report, priorities, reproduce steps, and the test-case table. Prefixed copies use `2026-12-06-0420-ET-`.
- `evidence/` — screenshots (desktop, ISBN cases including 979-0 and the bad check digit, typo prices, valid preview, Copy/Download caps, Ctrl+P, locales, mobile, Firefox).
- `official/` — unmetered live preview `live-preview-harbor-falls.xml` (XSD-PASS, sha256 `ff9c49c0ae9ac9a608d241239e7f75d7766f7a87317101e303fde53a4ac2dee7`); engine samples (Harbor Falls, escaping, CJK/multi, 979-0); `playwright-print-css-layout.pdf` is a Playwright print-media capture at remain 0 showing the $1 print-guard sheet, not a user download.
- `xsd/xsd3.0/` — official ONIX 3.0 Revision 8 reference XSD and Codelists Issue 75, used with lxml `XMLSchema` (libxml2). `xmllint` was not installed on the test box.
- `analysis/` — Playwright summary, JS hashes, XSD results, privacy POSTs, print-guard snippet, usage.check evidence.
- `live/` — page HTML, JSON-LD, and the small UI / engine chunks. The large ToolPage chunk is omitted; only the print-guard snippet is kept.
- `src/` — extracted `onixGenerator.ts`, `OnixGenerator.tsx`, `copyThenCount.ts`, `shared.tsx`.
- `cites/` — EDItEUR list 5 / 15 / 23 HTML, Google Play ONIX help text extract (the raw 1.8 MB HTML is omitted), YouTube description for `ihQfbYIUolw`.
- `scripts/` — Playwright deep test and offline engine + XSD script.
- `now/` — raw usage snapshots per context.

## Retest after a fix

1. `9790123456785` must be rejected as ISBN-13 / ProductIDType 15. `5012345678900` must still be rejected. `978-1-4028-9462-6` must still be accepted and XSD-valid.
2. At 0 remaining, Copy XML and Download .xml must still open the cap and must not emit a file. Ctrl+P at 0 must open the same cap. A print preview must not quote “$1 day pass” on a Premium tool (it should follow the $3 / $9.99 copy, or not print at all).
3. If remain ≥ 1, Download .xml once, XSD-validate those bytes (must be unmarked), then confirm a same-file re-download in that visit does not take a second use. A first Download after Generate in the same visit is unmetered and intended.
4. Confirm the FAQ no longer says a bare “978 or 979” rule. Confirm the YouTube description still says 2 uses/day and add the $3 / $9.99 prices if they are still missing.
5. Re-run axe on the green success line. Recheck 320/360 overflow.

## Notes

Guest evidence only. All five usage hunts opened at 0 remaining on the Premium pool, so official Download .xml files are UNVERIFIED-GATED. The default Harbor Falls path is already XSD-valid against ONIX 3.0.8 + Issue 75. Keep this tool separate from isbn-checker-converter and copyright-page-maker.
