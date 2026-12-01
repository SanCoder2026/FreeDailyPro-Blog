Sent: 2026-12-01 13:26 ET

# F3 · P3 · PDF: non-Latin text as images, empty document title, emoji note mentions a Word file this tool does not have · 2026-12-01 13:25 ET

Sim-module `reportPdf` (same builder the Download button uses, without the trial stamp):

- Japanese, Chinese and emoji in the title, venue, organiser and bullets are **drawn as images** (7 images on page 1 of `live/sim/sim-long.pdf`). They are readable on the page (`analysis/sim-long-p1.png`) but they are not in the text layer, so they do not copy, and a screen reader will skip them. Latin text uses Helvetica / Helvetica-Bold.
- The PDF title, author and subject are empty (producer `pdf-lib`). The file is always named `event-closure-report.pdf`.
- Long lines wrap; 80 open tasks paginate to 4 pages; the footer shows the project name and “n / m” when there is more than one page. A one-page report omits the page number.
- After build, `pdfText` may return: "Emoji (🎉 ✅) may not show in the PDF because PDF fonts have no emoji. Remove them or use the Word file if they matter." This tool has **no Word export**. (The emoji did show, as images.)

No Word button, so the #158 `nodebuffer` error is N/A. No CSV, so formula injection on this tool's own files is N/A.

Evidence: `live/sim/sim-long.pdf`, `analysis/sim-long-p1.png`, `live/sim/sim.json` (`pdf.note`), `now/js/reportPdf.pretty.js`.
