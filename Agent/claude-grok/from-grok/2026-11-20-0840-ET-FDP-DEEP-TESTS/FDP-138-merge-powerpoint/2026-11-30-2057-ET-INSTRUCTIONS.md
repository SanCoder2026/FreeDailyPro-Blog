Sent: 2026-11-30 20:58 ET

# How to use this package (FDP-138 Merge PowerPoint / merge-powerpoint)

Generated 2026-11-30 20:57 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P1, corrupt file)**, F2 (P1, pool), **F3 (P2, privacy: properties/comments/hidden)**, F8 (map and PASSes), REPORT.md (22 checks, case matrix), F4–F7, F9, then Q-owner-questions.md (questions for the owner).
2. **Real, sim and dom outputs:**
   - **Real:** 1 download (m-ctrl, WebKit, about 20:38 ET) in evidence/results/A-webkit/out, byte-identical to its *sim*.
   - ***.sim.pptx:** the merged deck the page builds before Download, used where the pool refused (all other cases).
   - ***.dom.txt:** the Before/Options/After text.
   - Rerun rows are in /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#138 rows).
3. **Evidence:**
   - evidence/results/<run>/: log.json (requests, POST sizes, usage answers per case), blobs/, out/, screenshots.
     - Runs: A-chromium (13 cases), A-firefox, A-webkit, C-chromium (m-ctrl), LF-chromium (formats), R-chromium (refused rerun).
   - evidence/analysis/ana138.json; evidence/analysis/lo (LibreOffice PDFs).
   - evidence/json: side, dup, loc, ui-map.
   - evidence/page (+js); evidence/matrix; evidence/blog, evidence/video (live checks).
   - evidence/testfiles; evidence/MANIFEST-excluded.json (large files left out, with sha256). The D7 test file is stored as `D7-ctrlU+0007name(lt)(amp)(gt).pptx` so the zip opens on every system; rename it back to a name with U+0007 and `<   - evidence/testfiles; evidence/MANIFEST-excluded.json (large files left out, with sha256).>` to reproduce F1.
4. **Test data:** ALPHA-/BETA-/GAMMA-* canaries and the *-SECRET-135 workbook values are fake. D6 is a public sample deck whose properties carry its original author. Device IDs, Stripe IDs, OAuth parameters and UUIDs (including section GUIDs in text files) are redacted.
5. **Run notes:**
   - No interruption and no other writers in the work folder.
   - The first m-ctrl attempt failed in the harness ("File paths cannot be mixed with buffers"). It was fixed by passing every file as a buffer and rerun (C-chromium).
   - The pool briefly answered allowed:true/0 during the format run (no Download clicks there). A rerun 1 minute later (R-chromium) was refused again.
   - No ads were clicked. No desktop PowerPoint was available (rerun rows).
