Sent: 2026-11-30 03:33 ET

Sent: 2026-11-30 03:33 ET

# FDP-109 image-filters: how to use this package
- **Read first:** REPORT.md (intent, 22 checks, measurements), then PRIORITIES.md (what to fix), REPRODUCE.md (steps), findings/ (one file per issue), and test-cases.md.
- **Evidence:**
  - evidence/json: raw run logs.
  - evidence/analysis: metrics.json, table.txt, cross.txt, and the halo/blur images.
  - evidence/results:
    - sim/ = what a guest gets (with badge);
    - simraw/ = before the badge;
    - prev/ = the preview canvas.
    - Big files are listed in evidence/MANIFEST-excluded.json with their sha256.
  - evidence/cases: screenshots, including the right-click menus.
  - evidence/matrix, evidence/video (frames and sheet), evidence/blog, evidence/testfiles.
- **Important ("sim"):**
  - The 10-use Professional trial pool for the network was already empty on 2026-11-30 (ET) before this test. So every output here was produced by calling the page's own export (`operations` `g`) and trial-badge (`ToolPage` `I`) functions inside the live page, with the same file and settings the Download button uses.
  - They are marked `sim` everywhere. The 2026-11-30 #108 sims of the same kind were byte-identical to real downloads.
  - The real-download rerun is a row in /workspace/deep/RERUN-AFTER-RESET.md.
- **Retest:**
  1. `cd /workspace/deep/tools-env`.
  2. Run `node px109-live.js corpus` (and `FF=1 SUF=-ff`, `WK=1 SUF=-wk`; `WANT=0/` waits for a fresh profile with uses left; `WANT=1` accepts any).
  3. Then run `python3 ../109-filters-work/scripts/analyze109.py corpus.json corpus-ff.json corpus-wk.json` and `python3 ../109-filters-work/scripts/cross109.py`.
  - Charging: `node px109-live.js download` right after the 7 PM ET (midnight UTC) reset.
  - At 0: `node px109-live.js zero`.
  - Other runs: privacy, misc, perf, axe-loaded, overlap, kbd, share, drive, qb (quickbuy; stops at the email dialog/Stripe).
- **Rules kept:** guest only, no card, no ad clicks, no API/MCP testing, no site changes. Stripe/OAuth IDs and device IDs are redacted.
