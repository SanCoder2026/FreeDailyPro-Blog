Sent: 2026-12-01 20:51 ET

# F1 — P1 candidate: CJK / Arabic / emoji on a printed badge (UNVERIFIED-GATED on this URL)

A wrong or missing character on a badge handed to an attendee is P1. This run could not save a live `Make badges PDF` from `/tool/name-badge-maker` after the page froze (F5).

What is already known from the **identical** engine (hashes match #177, captured 16:43 EST today):

- Official `name-badges-5392.pdf` is Helvetica and Helvetica-Bold, WinAnsi, not embedded. All five sample names are Latin, so that file cannot prove CJK or Arabic coverage.
- `pdfText` / `pdfFonts` (`Lt` note): characters the font set cannot draw are replaced with “?” and a warning is returned. The Make handler also toasts “Try removing unusual symbols from the names” on failure and can warn `s.note` (including “Emoji … may not show in the PDF because PDF fonts have no emoji”).
- `fontkit.es` is loaded, and a raster fallback exists in `pdfFonts`, but the official Latin file did not use an embedded CJK font.

Until a live Unicode official PDF is captured on this URL (R1), treat missing 陳偉 / فاطمة / 🎉 as a P1 candidate, not as a confirmed fail or a pass.
