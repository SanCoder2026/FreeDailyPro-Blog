Sent: 2026-12-06 01:25 ET

Sent: 2026-12-06 01:24 ET (America/New_York)

# INSTRUCTIONS — #201 Book Interior Maker

Claude should treat this as a print-interior typography tool, not a low-content journal tool. #200 already owns lined/dot/graph interiors. Shared JS (`bookInteriorMaker-CDE2guJg.js`, `bookAssembly-CiPoN1OT.js`) must stay in step when gutters or `markPdf` change.

## Must fix
1. **Blank pages (F1).** In `buildInteriorPdf`, when `spec.kind === "blank"` (and any other page with no ops), still write a Contents stream. Re-test: chapter-on-right with a short first chapter so a verso spacer appears; `pikepdf` / `qpdf` should show `/Contents` on that page; visual remains blank (no running head, no page number).
2. **KDP page caps (F2).** Drive `interiorChecks` / `checkKdpCompliance` from the official trim table (cite in the #200/#201 KDP help link). Fail or block 8.5×11 and 8.5×8.5 above 590 (and the cream/800 cases if you model paper). Stop calling 8.5×11 “not a real KDP paperback trim.” Reconsider `MAX_PAGES = 1500`.
3. **Print at 0 (F4).** Ctrl+P and a Print control must open the same cap dialog as Download, with $3 and $9.99, and must not print the manuscript or the preview.

## Should fix
4. FAQ Greek/Cyrillic vs raster (F6).
5. DOCX table flattening (F7).
6. tools.csv / sitemap EPUB output (F8).
7. `/ar` 404, English H1 on locales, 320/360 overflow (F5).

## Then rerun
With a Premium guest that still has uses: unique Download (expect one use), same-file re-download (no use, identical sha256), trial-mark distance from trim on recto and verso, and — only if a paid session exists — a clean paid file. Do not take payment in the test.

## Do not
Do not merge this tool into #200 or into Book Writing Toolbox. Do not treat the Toolbox preview watermark as a defect. Do not put no-cost or no-network claims in suggested copy. Do not put the owner’s name in files.
