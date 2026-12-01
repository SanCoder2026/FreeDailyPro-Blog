Sent: 2026-12-01 05:33 ET

# F1 (P2): trial PDFs have no mark, while the cap dialog says a pass removes it · 2026-12-01 05:33 ET

**Seen (real):** a fresh guest with 10 uses made two PDFs at 05:26 ET (`evidence/results/charge/`). Neither has "Created with FreeDailyPro.com" text, badge drawings or an annotation (pymupdf + pdftotext: 0 matches). A real #153 Letter PDF from the same stamper has the badge at x 449.6–598 pt, 14–34 pt from the bottom.

**Cap dialog at 0 uses (dom):** "Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images."

**Cause (code, `ToolPage-sBkL1Tdt.js`):** the download helper stamps a PDF only when `Oe()` is true, and `Oe()` skips any tool whose id matches
`/compress|password|protect|unlock|decrypt|repair|redact|sign|linearize|pdf-a\b|bookmark|bates|exhibit/`. The unanchored `sign` matches "open-house-**sign**-in-sheet". In the id list in the same file, `banner-sign-maker` and `email-signature-generator` match too (code only, not tested live).

**Fix:** match exact tool ids for the signing exemption (for example `sign-pdf`). Owner decision first (Q1).

**After a fix:** the footer host line sits 27–40 pt from the bottom and can reach the right edge, so the badge would cover the end of a long host line (composite `analysis/composite-footer-vs-badge.png`; RERUN R3). Rows end 92+ pt from the bottom, so the badge would not touch rows.
