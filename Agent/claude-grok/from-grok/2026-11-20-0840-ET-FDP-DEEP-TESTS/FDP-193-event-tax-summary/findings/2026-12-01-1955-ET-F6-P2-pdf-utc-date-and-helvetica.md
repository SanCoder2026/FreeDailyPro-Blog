Sent: 2026-12-01 19:56 ET

# F6 — P2 — Official PDF “Prepared” date is UTC; fonts are Helvetica WinAnsi

## What

The official sample PDF (2,635 B, 19:52:18 EST, Letter, 1 page, pdf-lib, footer mark present) has the subtitle “Currency USD. Prepared 2026-12-02.” The file was built at 19:52 America/New_York on 1 December 2026, which is 00:52 UTC on 2 December. The date comes from `new Date().toISOString().slice(0, 10)` in `EventTaxSummary-OcUwcQ5Z.js`. After 19:00 America/New_York, a tax summary prepared “today” in the user’s locale is dated tomorrow.

Fonts are Helvetica / Helvetica-Bold, WinAnsi, not Unicode. Official typo / CJK / Arabic / emoji PDFs were not exported (Premium uses were spent on the sample). The same stack dropped those glyphs on #190 and #192. This page’s PDF is an aggregated type-and-rate list, so missing item names are less likely than on a guest sheet, but a project name or currency label in another script would still be at risk.

## Why it matters

A document sent to an accountant should not silently show the next UTC calendar day when it was prepared on the evening of the 1st, local time.

## Suggested fix

Print the prepared date in the project timezone (`timeZone` is already on the Event project) or in America/New_York for US-locale projects, with an explicit offset or zone abbreviation. Use a Unicode-capable font if project names or notes can be non-Latin. Do not add “works offline” wording.

## Evidence

Official `pdf-sample__event-tax-summary.pdf`, `analysis/pdf-sample-1.png`, `pdffonts`. Engine `V = () => new Date().toISOString().slice(0, 10)`.
