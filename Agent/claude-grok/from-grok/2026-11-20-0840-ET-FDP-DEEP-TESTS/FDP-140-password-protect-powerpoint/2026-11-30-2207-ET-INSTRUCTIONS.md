Sent: 2026-11-30 22:07 ET

# How to use this package (FDP-140 Password Protect PowerPoint / password-protect-powerpoint)

Generated 2026-11-30 22:07 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F7 (security PASSes: no P0)**, F3 (P1, pool), F1 (P2, password rules), F2 (P2, Word file "unlocked" as .pptx), REPORT.md (22 checks, case matrix), F4–F6, F8, then Q-owner-questions.md (questions for the owner).
2. **Real, sim and dom outputs:**
   - **Real:** 4 downloads (lk-basic, lk-weak Chromium; lk-uni, ul-own-right WebKit) in evidence/results/{A-chromium,D-webkit}/out. Each is byte-identical to its *sim*.
   - ***.sim.pptx:** the locked/unlocked file the page builds before Download (all other cases).
   - ***.dom.txt:** page text after the drop and after Lock/Unlock.
   - Rerun rows: /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#140 rows).
3. **Evidence:**
   - evidence/results/<run>/: log.json (every request with host and POST size, `pwHits`, usage answers, storage dumps), blobs/, out/, case screenshots. Runs: A-chromium, B-chromium, C-firefox, D-webkit, side, dup.
   - evidence/analysis/ana140.json; evidence/results/side (drop toasts, phones, locales) and evidence/results/dup (PDF tool comparison, back links); cap dialogs in evidence/results/<run>/cap-dialog-*.png; evidence/page (+js); evidence/matrix; evidence/blog.
   - evidence/testfiles; evidence/MANIFEST-excluded.json (large files left out, with sha256). P7 is stored as `P7-ctrlU+0007name(lt)(amp)(gt).pptx`; rename it to reproduce.
4. **Test data:** every password in this package is a throwaway test string (test-cases.md); no real credentials were used. OMEGA-* canaries are fake. Device IDs, Stripe IDs, OAuth parameters and UUIDs are redacted.
5. **Run notes:**
   - No interruption and no other writers in the work folder.
   - A-chromium logged hosts as empty because of a harness bug (a name clash); fixed before B-chromium, and the password search in A covered every request anyway.
   - B-chromium ran with `nodl` to save trial uses. python3-uno was installed on the box for the LibreOffice password test. No ads were clicked. No desktop PowerPoint was available (rerun row).
