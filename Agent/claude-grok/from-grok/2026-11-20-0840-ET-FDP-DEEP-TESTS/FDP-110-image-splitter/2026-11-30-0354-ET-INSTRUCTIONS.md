Sent: 2026-11-30 03:54 ET

Sent: 2026-11-30 03:54 ET

# FDP-110 image-splitter: how to use this package
- **Read first:** REPORT.md (intent, 22 checks, measurements), then PRIORITIES.md (what to fix), REPRODUCE.md (steps), findings/ (one file per issue), and test-cases.md.
- **Evidence:**
  - evidence/json: raw run logs (corpus × 3 engines + iPhone/Pixel, misc, zero, privacy, axe, overlap, quickbuy, keyboard).
  - evidence/analysis: analyze110.json/.txt and img/ (guest vs raw reassembled grids, carousel).
  - evidence/results: sim/ = what a guest gets (with badges); simraw/ = before the badge step; prev/ = the preview JPEGs (incl. ZZ1–ZZ3 at 0 uses). Big files are listed in evidence/MANIFEST-excluded.json with sha256.
  - evidence/cases: screenshots incl. the right-click menus (CTX-*) and Quick Buy.
  - evidence/matrix, evidence/video (frames, contact sheet, transcript), evidence/blog (guide + sibling pages), evidence/testfiles.
- **Important ("sim"):**
  - The 10-use Professional trial pool for the network was empty for the whole session on 2026-11-30 (ET). Every ZIP here was produced by re-running the Split handler in the live page with the page's own decode, JSZip and trial-badge (`ToolPage` `I`) functions, same file and settings; `q()`/`W()` copied verbatim. They are marked `sim` everywhere.
  - Real-download rerun rows: /workspace/deep/RERUN-AFTER-RESET.md (#110).
- **Retest:**
  1. `cd /workspace/deep/tools-env`.
  2. `node px110-live.js corpus` (and `FF=1 SUF=-ff`, `WK=1 SUF=-wk`; `WANT=0/` waits for a fresh profile with uses left; `WANT=1` accepts any; `SPEC=G01,IG1` for a subset; `DEV="iPhone 13"`).
  3. `python3 ../110-splitter-work/scripts/analyze110.py`.
  - Charging: `node px110-live.js download` right after the 7 PM ET (midnight UTC) reset. At 0: `node px110-live.js zero`.
  - Other: privacy, misc, px110-axe-loaded, px110-ctx (headed, Xvfb :97), px110-overlap, kbd, share, drive, qb quickbuy (stops at the email dialog/Stripe).
- **Rules kept:** guest only, no card, no ad clicks, no API/MCP testing, no site changes. Stripe/OAuth IDs and device IDs are redacted.
