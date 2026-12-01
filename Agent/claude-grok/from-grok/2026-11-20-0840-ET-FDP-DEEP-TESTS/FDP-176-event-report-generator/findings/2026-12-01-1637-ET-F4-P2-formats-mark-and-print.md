Sent: 2026-12-01 16:38 ET

# F4 — P2: official PDFs, the mark, and Ctrl+P

## Official files (real)

All times America/New_York. Metadata title is empty on every pdf-lib file. “Created with FreeDailyPro.com” is a bottom-right pill; these one-page (or 5-page landscape) files have no page-number collision.

| File | When | Strip | Notes |
|---|---|---|---|
| `event-closure-report.pdf` (3,307 B, 1 Letter) | 16:17 | 2→1 | Finance and attendance match independent maths; no tax sentence; mark present |
| `certificates.pdf` (12,762 B, 5 Letter landscape) | 16:17 | 1→0 | Five names; date is today (F2); mark on each page; one use for the whole set |
| `event-profit-and-loss.pdf` saved as `profit-statement.pdf` (2,400 B, 1 Letter) | 16:20, fresh context | 2→1 | Tax line and per-head (5) present; mark present |
| `dietary-and-access-summary.pdf` saved as `dietary-access-summary.pdf` (2,280 B, 1 Letter) | 16:20 | 1→0 | Food and access lists; mark present |

Copy closure text at 0 remaining succeeded (843 characters) and matched the official PDF finance block.

Certificate ZIP and profit/dietary CSV/Excel were not downloaded. Certificate code: one `logUsageNow` then either one PDF or one ZIP of many files (cap 500). Preview of the first certificate is built in a `useEffect` without a usage call.

CJK: the Certificates UI warns that some scripts are “printed as a picture of the text.” This sample used Latin names (Fatima Al-Sayed extracts as text). No Word button (the #158 `nodebuffer` error is N/A).

There is no QR code or verification URL on the certificates. Certificate Maker JS (`CertificateMaker-DFiALp5u.js`) has optional signature pictures and optional certificate numbers only. Long-name / Unicode fit was not stress-tested beyond Fatima Al-Sayed and the sample Latin names; CJK is documented in the UI as an image of the text.

## Ctrl+P

A Playwright `page.pdf()` of the closure step (3 Letter pages, 16:31 ET) includes the form, preview, site chrome and the pass-key warning, and **no** “Created with FreeDailyPro.com” mark.

Suggested direction: set the PDF title metadata. A dedicated print layout would be clearer if print is a product path. Do not use the word “free” or “works offline” in new copy.
