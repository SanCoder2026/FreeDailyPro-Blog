Sent: 2026-11-30 16:56 ET

# How to use this package (FDP-131 Word to PowerPoint)

Generated 2026-11-30 16:56 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P0, privacy)**, then F3 (P1), then REPORT.md (22 checks, case matrix), then F2, F4–F12 and Q-owner-questions.md.
2. ***sim* outputs:** every deck was captured from the Blob the page builds. The trial pool was 0 all session and Download is gated, so these are the bytes Download would hand over. Real downloads, charging, desktop PowerPoint and Google Slides are rerun rows in RERUN-AFTER-RESET.md / SIGNIN-NEEDED.md.
3. **Device runs:** iPhone 13 and Pixel 7 in evidence/results are device emulation on Chromium. The matrix (evidence/matrix) used real WebKit for iPhone/iPad. Firefox and WebKit live runs are in results/ff and results/wk. results/extra is B06.
4. **Evidence:**
   - evidence/results/<run>/: result.json (requests, POST sizes, outline text, notes, alerts, dialogs), shots, blobs (≤ 400 KB; larger listed in MANIFEST-excluded).
   - evidence/analysis: ana-main/extra.txt/json (slide text, links, canaries, STORED parts, control characters, python-pptx); lo-open-all.txt; engines-identical.txt; matrix-summary.txt; key-slides.jpg; render/ (LibreOffice pages, and the LibreOffice PDF of D01 for "what the document shows").
   - evidence/json: side.json, drop.json, pick.json, logs.
   - evidence/page: HTML, expanded FAQ text, JSON-LD, links and the JS modules (WordToPowerPoint, OfficeToPowerPoint, markdownDeck, xmlLite, SlideUi, SlideLook, legacyDeck, pptxRasterize).
   - evidence/blog, evidence/video, evidence/matrix, evidence/testfiles.
5. **Test data:** SECRET-*-131 values are fake; the GPS photo is synthetic (public landmark). IDs (device, Stripe, UUIDs) are redacted.

**Retest:** see test-cases.md.
