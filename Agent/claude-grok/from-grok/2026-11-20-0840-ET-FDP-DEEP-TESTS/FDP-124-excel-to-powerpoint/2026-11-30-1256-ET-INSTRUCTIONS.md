Sent: 2026-11-30 12:56 ET

# How to use this package (FDP-124 Excel to PowerPoint)

Generated 2026-11-30 12:56 ET.

1. **Reading order:** PRIORITIES.md, then REPORT.md (22 checks and the case matrix), then findings/F1–F10 and Q-owner-questions.md. There is no P0. F1, F2 and F3 are P1.
2. ***sim* outputs:** each deck was captured from the Blob the page builds for its preview and size line, because the trial pool was 0 all session and Download is gated. These are the bytes Download would hand over. Real downloads, charging and desktop-PowerPoint checks are rerun rows in RERUN-AFTER-RESET.md.
3. **Interruption:**
   - The run was interrupted at about 12:53 PM ET, while the docs were being written.
   - When it resumed, I checked that no other process was writing to the work folder: the only recently changed files were this run's own.
   - Nothing was rerun. The live cases (main, extra, ff, wk, iphone13, pixel7, the four time-zone runs and the timing probes), the analysis and the renders were already complete. Only the docs, ledger rows and zip were finished afterwards.
4. **Evidence:**
   - evidence/results/<run>/: result.json with outlines and page text, shots and blobs. Main and extra keep decks ≤ 1.5 MB; the rest are listed with sha256 in MANIFEST-excluded.json.
   - evidence/analysis: ana-*.json, ana-summary.txt and render PNGs.
   - evidence/json: timing, a11y, save, quickbuy.
   - evidence/matrix, evidence/page (HTML, JS including the SheetJS chunk, expanded FAQ), evidence/blog, evidence/video and evidence/testfiles.
5. **Test data:** every SECRET-*-124 value is fake.

**Retest:** see test-cases.md.
