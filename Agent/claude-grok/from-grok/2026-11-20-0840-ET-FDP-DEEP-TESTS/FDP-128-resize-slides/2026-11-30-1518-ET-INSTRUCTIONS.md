Sent: 2026-11-30 15:19 ET

# How to use this package (FDP-128 Resize PowerPoint Slides)

Generated 2026-11-30 15:18 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P0)**, then REPORT.md (22 checks, case matrix), then F2–F8 and Q-owner-questions.md.
2. ***sim* outputs:** every resized deck was captured from the Blob the page builds after each setting change. The trial pool was 0 all session and Download is gated, so these are the bytes Download would hand over. Real downloads, charging and desktop PowerPoint are rerun rows in RERUN-AFTER-RESET.md.
3. **Device runs:** the iPhone 13 and Pixel 7 runs in evidence/results are device emulation (viewport and user agent) on the Chromium engine. For the iPhone 13 A01 case, clicks were dispatched because header text blocked taps (F4). The matrix (evidence/matrix) used real WebKit for the iPhone and iPad profiles. The Firefox and WebKit live runs are in results/ff and results/wk.
4. **Evidence:**
   - evidence/results/<run>/: result.json (requests, POST sizes, report text, warnings, dialogs), shots, blobs (main and extra: all outputs ≤ 400 KB plus four R01 samples, A01, A02, A03 and A08; the other R01 outputs, the 87 MB output and the engine copies are listed with sha256 in MANIFEST-excluded.json).
   - evidence/analysis:
     - ana-*.txt/json (per-shape before → after, EXPOSED, aspect);
     - renders (before/after);
     - exposure-before-after.jpg;
     - content-before-after.jpg;
     - engines-identical.txt.
   - evidence/json: side.json.
   - evidence/page: HTML, FAQ text, JSON-LD and the JS modules (ResizeSlides, pptxResize, pptxMutate, pptxEdit, pptxClean, SlideUi, and PresentationStudio for the Finisher check).
   - evidence/blog, evidence/video, evidence/matrix, evidence/testfiles (≤ 500 KB).
5. **Test data:** SECRET-*-128 values are fake. No real data was used.

**Retest:** see test-cases.md.
