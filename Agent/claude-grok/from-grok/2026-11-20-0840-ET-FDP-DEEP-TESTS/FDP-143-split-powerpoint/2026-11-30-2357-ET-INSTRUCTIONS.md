Sent: 2026-11-30 23:57 ET

# How to use this package (FDP-143 Split PowerPoint / split-powerpoint)

Generated 2026-11-30 23:57 ET.

1. **Reading order:**
   - PRIORITIES.md;
   - findings/F1 (P1, other parts' names left in each part);
   - F2 (P1, pool and charging);
   - F7 (what passed, incl. no upload and no content leak);
   - REPORT.md (22 checks, case matrix);
   - F3, F4, F5, F6, F8;
   - Q-owner-questions.md.
2. **Real, sim and dom outputs:**
   - **Real:** 1 Chromium download (R12, evidence/results/T-pre/out), byte-identical to its *sim*.
   - ***.sim.pptx / *.sim.zip:** what the page builds before Download (ZIPs stay packed; scripts/ana143.py unpacks them).
   - ***.dom.txt:** the plan, errors, file list and page text.
   - Rerun rows are in /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#143 rows).
3. **Evidence:**
   - evidence/results/<run>/ (log.json, blobs/, out/, screenshots; runs T-pre, A, A3, B, side);
   - evidence/analysis (ana143.json, ana143.txt);
   - evidence/page (+js);
   - evidence/matrix;
   - evidence/testfiles.
   - Large outputs (the B01 ZIPs, L1 ZIP) are listed in MANIFEST-excluded.json with their SHA-256 and the command that rebuilds them.
4. **Test data:** all OMEGA-, DELETED-, HIDDEN-, ORPHAN- and EMBEDDED-FONT- values are fake; the font part is random bytes. Device IDs, Stripe IDs, OAuth parameters and UUIDs are redacted.
5. **Run notes:**
   - **Accidental parallel run:** the first full run A was started in the background and seemed to have stopped after two cases, so a second copy (A2, the same cases) was started. Both ran to the end in parallel. A2's outputs were identical to A's (part contents compared) and were deleted; A is kept.
   - O7E and B01EACH were rerun as A3: the file lookup for the control-character name was fixed, and the wait was raised from 5 to 20 minutes.
   - No other writers in the work folder.
   - No ads were clicked.
   - No desktop PowerPoint was available to view the empty sections/shows (rerun row).
