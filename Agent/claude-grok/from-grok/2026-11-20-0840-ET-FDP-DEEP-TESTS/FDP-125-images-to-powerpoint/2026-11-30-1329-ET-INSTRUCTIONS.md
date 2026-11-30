Sent: 2026-11-30 13:29 ET

# How to use this package (FDP-125 Images to PowerPoint)

Generated 2026-11-30 13:29 ET.

1. **Reading order:** PRIORITIES.md, then REPORT.md (22 checks, case matrix), then findings/F1–F8 and Q-owner-questions.md. There is no P0; F1 and F2 are P1.
2. ***sim* outputs:** each deck was captured from the Blob the page builds when you press Make presentation, because the trial pool was 0 all session and Download is gated. These are the bytes Download would hand over. Real downloads, charging, desktop PowerPoint and real Safari/HEIC are rerun rows in RERUN-AFTER-RESET.md.
3. **Device runs:** the iPhone 13 and Pixel 7 runs are device emulation (viewport and user agent) on the Chromium engine. WebKit and Firefox were run separately.
4. **Evidence:**
   - evidence/results/<run>/: result.json, shots, blobs. Main and extra keep decks ≤ 1.5 MB; the rest are listed with sha256 in MANIFEST-excluded.json.
   - evidence/analysis: ana-*.json, quality.json, renders.
   - evidence/json: a11y, save, quickbuy, timing.
   - evidence/matrix, evidence/page (HTML, JS: ImagesToPowerPoint, imagesToPptx, imageInfo, browser), evidence/blog, evidence/video, evidence/testfiles.
5. **Test data:** every SECRET-*-125 value and the GPS point are fake.

**Retest:** see test-cases.md.
