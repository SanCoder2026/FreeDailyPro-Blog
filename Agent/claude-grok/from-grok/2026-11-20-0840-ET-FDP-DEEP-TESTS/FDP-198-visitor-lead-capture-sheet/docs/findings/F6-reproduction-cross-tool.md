Sent: 2026-12-05 23:29 ET

# F6 — Cross-tool reproduction and engine notes

Shared with #185–#197: typo `Number()` boxes (F1), same-file re-download skip, Copy unmetered and not capped at 0, cap “PDFs and images” mark sentence, Ctrl+P unmarked page chrome at 0, hero “Ads-free unlimited usage” and missing tier chip, Helvetica WinAnsi Latin plus UTC `/CreationDate`, overflow 9 / 17 px, `/ar` 404, English H1 on locale pages, YouTube channel only, official blog omitting or mis-stating $1 / $4.99.

New or improved on this tool:

- `leadOps-D1HdMDUH.js` (2,590 B, sha256 `0ee60b086082cbd663864373e88725f9fe91c9cab6928131e338cc0832656321`) is **byte-identical** to Booth Manager #183.
- `csvParse-eP1CzDn2.js` matches #183 / #195 / #196 (UTF-8 BOM, CRLF, formula prefix).
- `pdfText-QCI7MBKX.js` (1,548 B, sha256 `544249d5563f9e505ed1fcbb943f417facf01a90c0b8ce9a6b06b4c0631c062c`) is **not** the older `pdfText-CynwHbJu.js` (`faa734e5…`). Latin stays Helvetica WinAnsi, but CJK, Arabic and emoji in the sheet **title** are drawn as a 626×128 image. The official Unicode A4 file shows “陳偉 / فاطمة / 🎉 leads” clearly, with “leads” still as text. The same raster path appeared on the #197 v2 Unicode badge PDF (see the v2 note in the #197 work folder). A leftover library note still talks about emoji not showing; this tool does not surface that toast on lead sheets.

#197 freeze (F5 in that pack): **did not recur** on this tool, and did not recur on name-badge-maker in a fresh Chromium with `serviceWorkers: 'block'`. Evaluates at 0.5 s, 2 s and 8 s all returned. That flag is what unblocked the #197 R1 / R2 rerun (1 Make, remain 10→9).
