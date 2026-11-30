Sent: 2026-11-30 14:47 ET

# How to use this package (FDP-127 PowerPoint Templates)

Generated 2026-11-30 14:47 ET.

1. **Reading order:** PRIORITIES.md, then REPORT.md (22 checks, case matrix), then findings/F1–F6 and Q-owner-questions.md. There is no P0 and no P1.
2. ***sim* outputs:** every .pptx and .potx was captured from the Blob the page builds on "Preview and download". The trial pool was 0 all session and the download buttons are gated, so these are the bytes Download would hand over. Real downloads, charging, desktop PowerPoint and Google Slides are rerun rows in RERUN-AFTER-RESET.md.
3. **Device runs:** the iPhone 13 and Pixel 7 runs in evidence/results are device emulation (viewport and user agent) on the Chromium engine. The matrix (evidence/matrix) used real WebKit for the iPhone and iPad profiles. Firefox and WebKit live runs are in results/ff and results/wk.
4. **Evidence:**
   - evidence/results/<run>/: result.json (requests, POST sizes, dialogs, card text, thumb sizes), shots, blobs (main only; engine blobs are listed with sha256 in MANIFEST-excluded.json).
   - evidence/analysis: ana-*.txt/json, LibreOffice renders, engines-identical.txt.
   - evidence/json: side.json (controls, save, share, Quick Buy redacted, head, axe, keyboard, phones, Deck Maker landing).
   - evidence/page: HTML, expanded text, JSON-LD and the JS modules (PowerPointTemplates, deckTemplates, pptxTemplate, pptxEdit, pptxClean, pptxSlides, pptxMutate).
   - evidence/blog, evidence/video, evidence/matrix.
5. **Test data:** none. The page takes no input; nothing was uploaded.

**Retest:** see test-cases.md.
