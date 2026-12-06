Sent: 2026-12-05 23:46 ET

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

## Status update — 5 December 2026 (America/New_York), v2 (sent zip not edited)

The #197 Playwright freeze **did not recur** in a fresh Chromium with `serviceWorkers: 'block'` (evaluates at 0.5 s, 2 s and 8 s all returned). A guest opened at 10 remaining, UTC day `2026-12-6`.

- **R1 (reduced, 1 use):** Typed `陳偉 | 北風 | 產品主管`, `فاطمة | Expo | منسقة`, `Alex 🎉 | Fun Co | Mascot`. Make badges downloaded `name-badges-5392.pdf` (162,195 B) as `live/rerun-v2/unicode-badges-v2.pdf`. Letter 612×792, 1 page, 3 of 6 cells used. CJK, Arabic **and** the emoji are visible as raster images (new `pdfText` image fallback). Latin text stays Helvetica. Default ribbon text is “My event”. Toast still said emoji may not show — stale; they did. `/CreationDate` is `D:20261206042433Z`. Trial pill in the margin. L7165 and a long-name / formula Make were not run, to stay near 2 uses.
- **R2 (reduced, same 1 use):** Make badges charged **10→9** (`usageToday` 0→1). Rapid re-download, Test page, Copy, Save, and at-0 were not run.

Full write-up: `docs/RERUN-v2-2026-12-05.md`. The 1 December zip was not modified.

## Status update — 5 December 2026, v3 (sent zip not edited)

See `docs/RERUN-v3-2026-12-05.md`.

- **R1 L7165:** verified (A4 geometry matches Avery L7165; QR present). Long-name / `=1+2` Make still open.
- **R2:** Test page charges while uses remain and is capped at 0. Rapid Make: 3 clicks, 3 charges. Save charges at N and is capped at 0. No Copy button.
- **R3:** Make / Test / Save capped at 0 with $1 / $4.99 and the PDF/image mark sentence. Ctrl+P at 0 is unmarked page chrome (3 Letter pages).
- **R4:** verified. Live `1e9` becomes 19; official PDF is 2 pages (166-million-page P1 candidate cleared). On-page counts for other typo strings can still show hundreds of sheets.
- **R5:** still cleared.
- **R6:** verified (9 / 17 / 0 px).
