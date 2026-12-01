Sent: 2026-11-30 21:39 ET

# How to use this package (FDP-139 Organize PowerPoint Slides / organize-slides)

Generated 2026-11-30 21:38 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F3 (P2, privacy leftovers)** for the P0 question, F1 (P1, small phones), F2 (P1, pool), F7 (map and PASSes, including "deleted content gone"), REPORT.md (22 checks, case matrix), F4–F6, F8, then Q-owner-questions.md (questions for the owner).
2. **Real, sim and dom outputs:**
   - **Real:** 7 downloads (o-del3 Chromium + Firefox; o-drag, o-dup4, o-mixed Firefox; o-mixed WebKit; o-big Chromium) in evidence/results/{T-chromium,A-firefox,A-webkit,C-chromium}/out. Each is byte-identical to its *sim*.
   - ***.sim.pptx:** the new deck the page builds before Download (all other cases).
   - ***.dom.txt:** Before / Order / Status / After text.
   - Rerun rows: /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#139 rows).
3. **Evidence:**
   - evidence/results/<run>/: log.json (requests, POST sizes, usage answers), blobs/, out/, case screenshots, grid screenshots.
     - Runs: T, A, B, C, D, R, LF (Chromium); A-firefox; A-webkit.
   - evidence/analysis/ana139.json + ana139.txt; evidence/analysis/lo (LibreOffice PDFs).
   - evidence/json: side, dup, loc; evidence/cases: mobile screenshots, quick buy, save dialogs.
   - evidence/page (+js); evidence/matrix; evidence/blog; evidence/video.
   - evidence/testfiles; evidence/MANIFEST-excluded.json (large files left out, with sha256). O7 is stored as `O7-ctrlU+0007name(lt)(amp)(gt).pptx`; rename it to reproduce.
4. **Test data:** OMEGA-/DELETED-/HIDDEN-/ORPHAN-* canaries are fake. "Jonathan Reed" in F05 is a fake name from #135. Device IDs, Stripe IDs, OAuth parameters and UUIDs are redacted.
5. **Run notes:**
   - No interruption and no other writers in the work folder.
   - Harness fixes, both rerun:
     - the first o-big run asked to duplicate a slide number that no longer existed after 2 deletions (fixed in C-chromium);
     - an earlier o-big run clicked "Remove hidden slides" on a deck without hidden slides.
   - The format run waited about 2 minutes per .pptm/.potx for the conversion reply. No ads were clicked. No desktop PowerPoint was available (rerun rows).
