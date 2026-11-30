Sent: 2026-11-30 05:43 ET

Sent: 2026-11-30 05:43 ET

# FDP-113 collage-maker: how to use this package
- **Read first:** REPORT.md (intent, 22 checks, charging table, sizes), then PRIORITIES.md (what to fix, owner questions), REPRODUCE.md (steps), findings/ (one file per issue), and test-cases.md.
- **Evidence:**
  - evidence/json: raw runs:
    - download.json (D01–D07 + Chromium corpus);
    - download-c2/-ff/-wk/-dev-iphone (other engines); download-ff2/-wk2 and download-dev-pixel-blocked-0541 are blocked retries only (see blocked-attempts.jsonl). The Pixel run's real results are in results/out-dev-pixel and dom-dev-pixel;
    - zero-z1..z3.json, broken.json (Z05);
    - pool.json (6 fresh profiles);
    - ui.json, a11y.json, quickbuy.json;
    - logs.
  - evidence/results:
    - `out*/` = files really downloaded (badged);
    - `dom*/` = the preview blob read from the page (clean);
    - large ones are reduced JPEG previews, and full files are listed with sha256 in evidence/MANIFEST-excluded.json.
  - evidence/analysis: sheet-dom.jpg (12 collages), badge-L05.png (two badges), cross-engine.txt, preview-vs-download.txt.
  - evidence/cases: screenshots (D01, D04, D05, D06 at 0, D07 old page at 0, Z08 cap dialog, U-series UI, iPhone).
  - evidence/matrix: devices/locales/geo/axe.
  - evidence/video: frames, contact sheet, captions, info.
  - evidence/page: HTML, text, JSON-LD, shipped JS incl. CollageMaker.pretty.js.
  - evidence/blog: guide and sibling tool pages.
  - evidence/testfiles: inputs (large ones listed in MANIFEST-excluded).
- **Important:**
  - All Generate/Download results are **real** (the Premium pool was separate from the spent Professional pool).
  - Several runs used extra fresh profiles because the server let some of them through (F2). Those uses were guest trial uses, with no card and no sign-in.
- **Retest:**
  - `cd /workspace/deep/tools-env && node px113-live.js download` in a fresh profile with Premium uses left.
  - Pool behaviour: `node px113-pool.js 6 15000`. Broken-file charge: `node px113-live.js broken`.
  - Cross-engine: `./px113-retry.sh ../113-collage-work/live/ff2.log WANT=1 FF=1 SUF=-ff2 NOEND=1 SPEC=...`.
- **Interruption:** the session was interrupted partway through packaging (about 05:42 ET). It resumed from the saved work in /workspace/deep/113-collage-work without redoing finished tests. After the resume: the c2 retry had finished (download-c2.json restored); the remaining Pixel retry was stopped because it was blocked by the server; the analysis was re-run; and the package was built.
- **Rules kept:** guest only, no card, no ad clicks, no API/MCP testing, no site changes. Stripe/OAuth IDs and device IDs are redacted.
