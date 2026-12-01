Sent: 2026-11-30 23:10 ET

# How to use this package (FDP-142 Replace Fonts in PowerPoint / replace-fonts-powerpoint)

Generated 2026-11-30 23:09 ET.

1. **Reading order:**
   - PRIORITIES.md;
   - findings/F5 (P1, pool and charging);
   - F1 (P2, long-form font tags give a broken file);
   - F2 (P2, fonts left behind; embedded copies of replaced fonts **are** removed);
   - F4 (P2, inputs and uploads);
   - F7 (what passed, incl. no upload);
   - REPORT.md (22 checks, case matrix);
   - F3, F6, F8;
   - Q-owner-questions.md.
2. **Real, sim and dom outputs:**
   - **Real:** none. The pool refused every download (22:42–23:02 ET; Chromium and Firefox).
   - ***.sim.pptx:** the file the page builds before Download (`<case>.s<step>.sim.pptx`, one per step).
   - ***.dom.txt:** the font table, the steps (status, errors) and the page text.
   - Rerun rows are in /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#142 rows).
3. **Evidence:**
   - evidence/results/<run>/ (log.json, blobs/, screenshots; runs A Chromium, B Firefox, C Chromium, side);
   - evidence/analysis (ana-A.json, ana142.txt);
   - evidence/page (+js);
   - evidence/matrix;
   - evidence/blog;
   - evidence/testfiles.
4. **Test data:** all FONTS-*, MARK-* and EMBEDDED-FONT-CANARY values are fake; font parts are random bytes, not real fonts. Device IDs, Stripe IDs, OAuth parameters and UUIDs are redacted.
5. **Run notes:**
   - No interruption, and no other writers in the work folder.
   - Run A first failed the "one font for everything" step (wrong argument); fixed and rerun from scratch.
   - Non-.pptx cases wait up to 120 s each.
   - No ads were clicked.
   - No desktop PowerPoint was available to confirm how PowerPoint treats the F1 file (rerun row).
