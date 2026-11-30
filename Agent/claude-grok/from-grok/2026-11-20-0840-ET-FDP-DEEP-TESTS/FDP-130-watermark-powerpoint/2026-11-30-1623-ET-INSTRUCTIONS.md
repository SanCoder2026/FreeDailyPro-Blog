Sent: 2026-11-30 16:24 ET

# How to use this package (FDP-130 Add Watermark to PowerPoint)

Generated 2026-11-30 16:23 ET.

1. **Reading order:** PRIORITIES.md, then REPORT.md (22 checks, case matrix), then findings F1–F12 and Q-owner-questions.md.
2. ***sim* outputs:** every deck was captured from the Blob the page builds after each setting change. The trial pool was 0 all session and Download is gated, so these are the bytes Download would hand over. Real downloads, charging, desktop PowerPoint and Google Slides are rerun rows in RERUN-AFTER-RESET.md / SIGNIN-NEEDED.md.
3. **Device runs:** iPhone 13 and Pixel 7 in evidence/results are device emulation on Chromium (iphone13b is the DISPATCH=1 rerun of B01). The matrix (evidence/matrix) and px130-phone.js used real WebKit for iPhone/iPad. Firefox and WebKit live runs are in results/ff and results/wk.
4. **Evidence:**
   - evidence/results/<run>/: result.json (requests, POST sizes, report text, alerts, dialogs), shots, blobs (≤ 400 KB; larger ones listed in MANIFEST-excluded).
   - evidence/results/extra: paste of U+000B, re-watermark, Remove on A01 (extra.json, X01, X03).
   - evidence/analysis: ana-main.txt/json; lo-open-all.txt; engines-identical.txt; matrix-summary.txt; main-before-after.jpg; text-aspect-remove.jpg; render/ (LibreOffice pages).
   - evidence/json: side.json, phone-widen.json, logs.
   - evidence/page: HTML and the JS modules (WatermarkPowerPoint, pptxWatermark, pptxMutate, pptxEdit, pptxClean, pptxFonts, legacyDeck, SlideUi, imageInfo).
   - evidence/blog, evidence/video, evidence/matrix, evidence/testfiles.
5. **Test data:** SECRET-*-130 and SECRET-*-122 values are fake; pictures are synthetic; the GPS point is a public landmark. IDs (device, Stripe, UUIDs) are redacted.

**Retest:** see test-cases.md.
