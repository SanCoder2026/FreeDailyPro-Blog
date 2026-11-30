Sent: 2026-11-30 15:47 ET

# How to use this package (FDP-129 PowerPoint Template and Theme Maker)

Generated 2026-11-30 15:47 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P1, privacy)**, then REPORT.md (22 checks, case matrix), then F2–F11 and Q-owner-questions.md.
2. ***sim* outputs:** every template was captured from the Blob the page builds after each setting change. The trial pool was 0 all session and Download is gated, so these are the bytes Download would hand over. Real downloads, charging, desktop PowerPoint and Google Slides are rerun rows in RERUN-AFTER-RESET.md / SIGNIN-NEEDED.md.
3. **Device runs:** the iPhone 13 and Pixel 7 runs in evidence/results are device emulation on Chromium. The matrix (evidence/matrix) used real WebKit for the iPhone and iPad profiles. Firefox and WebKit live runs are in results/ff and results/wk.
4. **Evidence:**
   - evidence/results/<run>/: result.json (requests, POST sizes, report text, notes, dialogs), shots, blobs.
   - evidence/results/paste: the pasted-name outputs (F3).
   - evidence/analysis:
     - ana-main.txt/json (per output: theme, fonts, canaries, EXIF, orphans, contrast);
     - lo-open-all.txt;
     - engines-identical.txt;
     - theme-before-after.jpg;
     - apply-cases.jpg;
     - fixed-colours-before-after.jpg;
     - render/ (LibreOffice pages).
   - evidence/json: side.json.
   - evidence/page: HTML, FAQ text, JSON-LD and the JS modules (TemplateThemeMaker, pptxTemplate, pptxSlides, pptxClean, pptxEdit, pptxMutate, SlideUi, xmlLite).
   - evidence/blog, evidence/video, evidence/matrix, evidence/testfiles.
5. **Test data:** SECRET-*-129 and SECRET-*-122 values are fake. Pictures are synthetic. The GPS point is a public landmark.

**Retest:** see test-cases.md.
