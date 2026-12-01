Sent: 2026-11-30 20:27 ET

# How to use this package (FDP-137 Find and Replace in PowerPoint / find-replace-powerpoint)

Generated 2026-11-30 20:27 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P1, privacy: old name left behind)**, F2 (P1, corrupt file), F3 (P1, pool), F8 (map, diff, PASSes), REPORT.md (22 checks, case matrix), F4–F7, F9, then Q-owner-questions.md (questions for the owner).
2. **Real, sim and dom outputs:**
   - **Real:** 9 downloads from one profile allowed at 20:03 ET, in evidence/results/C01-chromium/out. Each is byte-identical to its *sim*.
   - ***.sim.pptx:** the edited deck the page builds before Download, used where the pool refused.
   - ***.dom.txt:** the Before/After text.
   - Rerun rows for the sim-only cases are in /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#137 rows).
3. **Evidence:**
   - evidence/results/<run>/: log.json (requests, POST sizes, usage answers per case), summary.txt, blobs/, out/, screenshots.
   - evidence/analysis/ana137.json (per-part diff, XML validity, python-pptx, canaries left, docProps); evidence/analysis/lo (LibreOffice PDFs).
   - evidence/json: side, dup, loc, ui-map.
   - evidence/page (+js); evidence/matrix; evidence/blog, evidence/video (live checks).
   - evidence/testfiles.
4. **Test data:** ACME-* canaries, "Jonathan Reed" and the SSN-shaped number in S01 are fake. Device IDs, Stripe IDs, OAuth parameters and UUIDs are redacted.
5. **Run notes:**
   - No interruption and no other writers in the work folder.
   - The pool allowed one profile at 20:03 ET after a 19:57 ET refusal.
   - In the C01 Chromium run, slide 4 stayed unticked after c-skip4, so c-cjkword reports "2 matches… will stay". That is expected and its count is right.
   - The first format batch crashed on a logging bug and was rerun (all 8 complete).
   - No ads were clicked. No desktop PowerPoint was available (rerun rows).
