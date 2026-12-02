Sent: 2026-12-01 20:51 ET

# Rerun after reset — FDP-197

The 20:31 EST probe of `/tool/name-badge-maker` loaded, ran Sample, and captured SEO. From 20:33 EST onward, every Playwright session froze about 1 second after load, so **no official Make badges PDF, Test page, or Save project was saved from this URL**. Do these first when the page responds again and a guest has uses (UTC day rolls at midnight UTC / 19:00 America/New_York in winter).

| ID | Why | Steps | Needed uses |
|---|---|---|---|
| R1 | Official 5392, L7165 and Unicode PDFs on this URL | Sample (5 confirmed). Make badges PDF (5392 + QR). Make L7165. Type 陳偉 / فاطمة / 🎉 / a long name / `=1+2` and Make. Check CJK/Arabic glyphs vs “?”, QR decode, page size, trial mark, title, `/CreationDate` timezone, toast for too-long text. | 3 |
| R2 | Charging, rapid re-download, Test page, Copy, Save | Record uses for Make, Test page, rapid same-file clicks, Save project, at N, 1 and 0 remaining. Test page in the source does not call `logUsageNow`. | ≥8 |
| R3 | Cap and Ctrl+P at 0 | At 0: Make, Test page, Save. Capture cap text ($1 / $4.99, PDF/image mark sentence). Chromium print-to-PDF for mark/chrome. | 0 (after drain) |
| R4 | Typo display and start-at `1e9` | On a loaded sample, type walk-in and Start values from F4 and read `nb-count`. One official PDF with Start `1e9` to confirm page count is 2, not 166 million. | 1 |
| R5 | Freeze check | Time `document.body.innerText` at 0.5 s, 2 s, 8 s, 30 s after load in a single fresh tab (browser and Playwright). If the tab stays usable, the later freeze may have been box-specific. | 0 |
| R6 | Overflow 320 / 360 / 390 | Re-measure `scrollWidth - clientWidth` once the page stays responsive. | 0 |

Sheet maths, Avery geometry (from the same-engine #177 PDF), typo parsers, locale HTTP status, FAQ and blog wording, and JS hashes are already verified and do not need a full rerun.
