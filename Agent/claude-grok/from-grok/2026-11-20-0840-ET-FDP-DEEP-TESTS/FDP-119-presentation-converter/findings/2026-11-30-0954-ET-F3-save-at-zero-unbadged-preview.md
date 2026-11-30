Sent: 2026-11-30 09:54 ET

# F3 (P1, live) The PDF preview is the full, un-badged PDF, and it is there at 0 trial uses

Generated 2026-11-30 09:54 ET.

For every PDF / .odp / .ppt target the After area shows `<iframe title="Preview of the converted presentation" src="blob:https://www.freedailypro.com/…">`. The harness fetched that blob in 40 cases: byte-identical (same MD5) to the server answer, e.g. S03 PDF 61,708 B md5 82c8829e…; and it has **no "Created with FreeDailyPro.com" mark** (pdftotext count 0), while the real Download of the same result has the mark on all 6 pages.

At 0 uses (cap dialog "WE VALUE YOUR USAGE" on Download, e.g. G04, R01) the preview still holds the whole PDF. In desktop Chrome/Edge/Firefox the built-in PDF viewer inside the iframe has its own Download and Print buttons (not clickable from headless, so the final click is a rerun row). For .odp/.ppt targets the user can get the PDF version this way.

So: (a) save at 0 (owner decision P1), (b) badge bypass even while uses remain (badge is intentional).

Fix (placement): render the preview as page images (pdf.js canvas, or the existing SlideUi) instead of a raw PDF iframe, or badge the preview PDF too; keep the clean file only behind Download.
