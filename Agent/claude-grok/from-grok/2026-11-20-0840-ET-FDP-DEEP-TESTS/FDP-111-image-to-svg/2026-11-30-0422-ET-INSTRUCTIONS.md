Sent: 2026-11-30 04:22 ET

Sent: 2026-11-30 04:22 ET

# FDP-111 image-to-svg: how to use this package
- **Read first:** REPORT.md (intent, 22 checks, quality table), then PRIORITIES.md (what to fix), REPRODUCE.md (steps), findings/ (one file per issue), and test-cases.md.
- **Evidence:**
  - evidence/json: raw run logs (corpus × Chromium/Firefox/WebKit, misc, zero, privacy × 2, axe-loaded, keyboard, quickbuy).
  - evidence/analysis: analyze111.json and img/ (side-by-side sheets: logo colour counts, red/blue, alpha, 16-bit/orientation, line art/text zoom, photo).
  - evidence/results: svg/ (Chromium), svg-ff/, svg-wk/ = the SVGs each engine produced (read from the page's preview blob, `dom`). Files over the size limit are listed in evidence/MANIFEST-excluded.json with sha256.
  - evidence/baseline: potrace and vtracer SVGs of the same inputs.
  - evidence/cases: screenshots incl. the right-click menus (CTX-*), cap dialog, Quick Buy, Drive.
  - evidence/matrix, evidence/video (frames, contact sheet, transcript), evidence/blog (guide + sibling pages), evidence/page (tool HTML, text, JSON-LD, pretty-printed tool JS), evidence/testfiles.
- **Important ("dom"):**
  - The 10-use Professional trial pool for the network was empty for the whole session on 2026-11-30 (ET). Convert is not gated, so all traces are real conversions by the live page; the SVG was taken from the preview `<img>` blob (the same string Download saves, per code) and marked `dom`. No file was obtained through Download.
  - Real-download rerun rows: /workspace/deep/RERUN-AFTER-RESET.md (#111).
- **Retest:**
  1. `cd /workspace/deep/tools-env`.
  2. `node px111-live.js corpus` (and `FF=1 SUF=-ff`, `WK=1 SUF=-wk`; `SPEC=Q01-logo-c8,…` for a subset; `DEV="iPhone 13"`).
  3. `python3 ../111-svg-work/scripts/baseline111.py` (potrace/vtracer) then `python3 ../111-svg-work/scripts/analyze111.py` and `sheet111.py`.
  - Charging: `node px111-live.js download` right after the 7 PM ET (midnight UTC) reset. At 0: `node px111-live.js zero`.
  - Other: privacy, misc, px111-axe-loaded, px111-ctx (headed, Xvfb :97), kbd, share, drive, qb quickbuy (stops at the email dialog/Stripe).
- **Rules kept:** guest only, no card, no ad clicks, no API/MCP testing, no site changes. Stripe/OAuth IDs and device IDs are redacted.
