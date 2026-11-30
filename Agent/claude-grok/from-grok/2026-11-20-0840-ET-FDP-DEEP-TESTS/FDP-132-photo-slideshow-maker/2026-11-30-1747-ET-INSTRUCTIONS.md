Sent: 2026-11-30 17:48 ET

# How to use this package (FDP-132 Photo Slideshow Maker)

Generated 2026-11-30 17:47 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P1, privacy)**, F2, F3, F4 (P1, Premium pool), then REPORT.md (22 checks, case matrix), then F5–F11 and Q-owner-questions.md.
2. ***sim* outputs:** every deck in evidence/results was captured from the Blob the page builds (the Premium pool showed 0 for almost every profile; Download is gated). One real download (evidence/results/pool-out) came from a fresh profile the server let through; it equals its *sim* Blob except core.xml timestamps. Rerun rows: RERUN-AFTER-RESET.md / SIGNIN-NEEDED.md.
3. **Device runs:** iPhone 13 (WebKit) and Pixel 7 (Chromium) are device emulation; the matrix (evidence/matrix) used real WebKit for iPhone/iPad.
4. **Evidence:**
   - evidence/results/<run>/: result.json (requests, POST sizes, photo list, notices, alerts, dialogs, heap), shots, blobs (≤ 400 KB; larger ones listed in MANIFEST-excluded with SHA-256).
   - evidence/analysis: ana-*.txt/json (media, EXIF, orientation, alt text, captions, transitions, XML, python-pptx), lo-open-all.txt, render/ (LibreOffice pages), render*.log (transitions LibreOffice keeps), key-slides-1/2.jpg, cjk-control/.
   - evidence/json: pool.json, pools.json, charge-try1/2.json, side.json, thrash.json, logs.
   - evidence/page: expanded FAQ/guide text, JSON-LD, links and the JS modules (PhotoSlideshowMaker, browser, imageInfo, imagesToPptx, SlideUi, pptxEdit, pptxClean).
   - evidence/blog, evidence/matrix, evidence/testfiles (small ones; the big sets are rebuilt by make132.py / make132b.py).
5. **Test data:** SECRET-*-125/132 values are fake; GPS is a public landmark. Device IDs, Stripe IDs and UUIDs are redacted.

**Interruption note:** the session was interrupted at about 17:47 ET on 2026-11-30, while the report was being sent back, after the zip was built. On resume (17:47 ET) I checked for other writers: no running test, LibreOffice or packaging process, and no file in the work folder newer than the zip. All runs, analysis and findings were already complete, so nothing was rerun. The only change on resume is this note; the package was rebuilt with a new time prefix.
