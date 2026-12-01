Sent: 2026-11-30 22:41 ET

# How to use this package (FDP-141 Repair PowerPoint File / repair-powerpoint)

Generated 2026-11-30 22:41 ET.

1. **Reading order:** PRIORITIES.md, then findings/F1 (P1, sections → false repair, double count, broken sections, charged), F2 (P1, outputs that LibreOffice can't open), F5 (P1, pool and charging), F7 (what passed, incl. "no upload / no resurrection"), REPORT.md (22 checks, case matrix), F3, F4, F6, F8, then Q-owner-questions.md (questions for the owner).
2. **Real, sim and dom outputs:**
   - **Real:** 4 Firefox downloads (C01, C06, C10, H1) in evidence/results/B-firefox/out, each byte-identical to its *sim*; the Chromium *sim* of the same cases has identical part contents.
   - ***.sim.pptx:** the repaired file the page builds before Download. ***.dom.txt:** the report text.
   - Rerun rows: /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#141 rows).
3. **Evidence:** evidence/results/<run>/ (log.json, blobs/, out/, screenshots; runs A-chromium, B-firefox, B-webkit, side); evidence/analysis (ana141.json, ana141.txt, lo-check.txt + the two hand-fixed files, lo/ PDFs); evidence/page (+js); evidence/matrix; evidence/blog; evidence/testfiles; evidence/MANIFEST-excluded.json (large files left out, with sha256). W4 is stored as `W4-ctrlU+0007name(lt)(amp)(gt).pptx`; rename it to reproduce.
4. **Test data:** GHOST-/ORPHAN-/OMEGA-/DELETED-* canaries are fake. Device IDs, Stripe IDs, OAuth parameters and UUIDs are redacted.
5. **Run notes:** no interruption and no other writers in the work folder. The first ana141 run stopped on a cross-device file move (fixed, rerun). .pptm/.potx cases waited 155 s each because no in-page message appears. No ads were clicked. No desktop PowerPoint was available (rerun row).
