Sent: 2026-11-30 18:28 ET

# How to use this package (FDP-133 Presentation Finisher / presentation-studio)

Generated 2026-11-30 18:28 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P0, privacy)**, F2 (P1, privacy), F9 (P1, Premium pool and charging), then F7 (what it combines + known-issue retest table), REPORT.md (22 checks, case matrix), F3–F6, F8, F10, F11 (replace/merge) and Q-owner-questions.md.
2. ***sim* outputs:** every deck in evidence/results/<run>/blobs was captured from the Blob the page builds (the bytes Download hands over); the Premium pool showed 0 for almost every profile. Three real downloads (evidence/results/pool-out) came from WebKit profiles the server let through while the strip said 0; they are byte-identical to the input/sim results (default steps change nothing). Rerun rows: RERUN-AFTER-RESET.md / SIGNIN-NEEDED.md.
3. ***dom* evidence:** live/dom (evidence/results/dom) are screenshots of the page's Before/After preview, not files.
4. **Device runs:** iPhone 13 and Pixel 7 in px133-live are Chromium device emulation; the matrix (evidence/matrix) used real WebKit for iPhone/iPad.
5. **Evidence:**
   - evidence/results/<run>/: result.json (requests and POST sizes, intake line, alerts, report text, before/after table, dialogs, usage answers), shots, blobs (≤ 400 KB; larger ones listed in MANIFEST-excluded with SHA-256).
   - evidence/analysis: ana-*.json (off-slide "exposed", canaries kept/removed, GPS, XML/control characters, python-pptx, stored entries, links), lo-open-all.txt, render/ (LibreOffice pages; IN_ = input decks).
   - evidence/json: pool*.json, pools.json, tz.json, side.json, recipe file saved at 0 uses, logs.
   - evidence/page: expanded FAQ/guide text, JSON-LD, links and the JS modules (PresentationStudio, pptxResize, pptxNumbers, pptxWatermark, pptxAccessibility, pptxClean, pictureCodecBrowser, SlideUi, useUploadApi, legacyDeck…).
   - evidence/blog, evidence/matrix, evidence/testfiles (≤ 500 KB; larger decks are rebuilt by scripts/make133.py from earlier packages).
6. **Test data:** SECRET-*, [Lnn], "Jonathan Reed" and SSN values are fake; GPS is a public landmark. Device IDs, Stripe IDs and UUIDs are redacted.
7. **Run notes:** the first main run was restarted once (a wait condition was too slow); cases resumed from result.json, nothing was lost. The E–G cases ran as a second run "main2" (the first run's copies of E01/E02 are kept in "main").
