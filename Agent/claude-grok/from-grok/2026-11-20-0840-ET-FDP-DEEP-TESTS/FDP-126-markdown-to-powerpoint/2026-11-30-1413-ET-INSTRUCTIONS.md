Sent: 2026-11-30 14:13 ET

# How to use this package (FDP-126 Markdown to PowerPoint)

Generated 2026-11-30 14:13 ET.

1. **Reading order:** PRIORITIES.md, then REPORT.md (22 checks, case matrix), then findings/F1–F8 and Q-owner-questions.md. There is no P0; F1 is the one P1.
2. ***sim* outputs:** every deck was captured from the Blob the page builds as you type. The trial pool was 0 all session and Download is gated, so these are the bytes Download would hand over. Real downloads, charging and desktop PowerPoint are rerun rows in RERUN-AFTER-RESET.md.
3. **Device runs:** the iPhone 13 and Pixel 7 runs in evidence/results are device emulation (viewport and user agent) on the Chromium engine. The matrix (evidence/matrix) used real WebKit for the iPhone and iPad profiles. Firefox and WebKit live runs are in results/ff and results/wk.
4. **Evidence:**
   - evidence/results/<run>/: result.json (requests, POST bodies, dialogs, XSS flags), shots, blobs. Main and extra keep every deck ≤ 1.5 MB; larger ones are listed with sha256 in MANIFEST-excluded.json.
   - evidence/analysis: ana-*.json/txt, renders, engines-identical.txt.
   - evidence/json: side.json, scale.json.
   - evidence/page: HTML, tool-expanded text, JSON-LD and the JS modules (MarkdownToPowerPoint, markdownDeck, SlideUi, pptxRasterize).
   - evidence/blog, evidence/video, evidence/testfiles. M15 (1 MB) is left out; make126.py rebuilds it.
5. **Test data:** SECRET-*-126 values and the .invalid canary hosts are fake. No real data was used.

**Retest:** see test-cases.md.
