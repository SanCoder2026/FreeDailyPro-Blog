Sent: 2026-11-30 04:51 ET

Sent: 2026-11-30 04:51 ET

# FDP-112 remove-background: how to use this package
- **Read first:** REPORT.md (intent, 22 checks, quality table), then PRIORITIES.md (what to fix), REPRODUCE.md (steps), findings/ (one file per issue), and test-cases.md.
- **Evidence:**
  - evidence/json: raw run logs (corpus × Chromium/Firefox/WebKit + iPhone/Pixel subset, misc, zero, privacy × 2, extra (model blocked, offline, slow networks, CPU throttle), axe-loaded, keyboard, quickbuy, probe requests).
  - evidence/analysis: analyze112.json (every cutout and baseline vs ground truth), summary112.md, img/ (comparison sheets on magenta S1–S5, edge zooms Z1–Z3).
  - evidence/results: png/ (Chromium), png-ff/, png-wk/, png-dev-iphone/, png-dev-pixel/ = the cutouts each engine produced (read from the page's result blob, `dom`), mostly as reduced JPEG-on-magenta previews or small PNGs; full-size PNGs are listed in evidence/MANIFEST-excluded.json with sha256.
  - evidence/baseline: rembg masks (u2netp, u2net, isnet-general-use) as small previews; evidence/gt: ground-truth masks (reduced); gt-manifest.json gives the dataset rows.
  - evidence/cases: screenshots incl. the right-click menus (CTX-*), cap dialog, offline screen, model-blocked toast, Quick Buy, Drive.
  - evidence/matrix, evidence/video (frames, contact sheet, transcript), evidence/blog (guide + sibling pages), evidence/page (tool HTML, text, JSON-LD, shipped JS incl. pretty-printed tool and backgroundRemoval modules), evidence/testfiles (small inputs; large ones listed in MANIFEST-excluded).
  - **Model files are not included** (u2netp.onnx 4.6 MB from the site; rembg models 176–224 MB). Get them from the site URL or `rembg` (`~/.rembg/models`).
- **Important ("dom"):**
  - The 10-use Professional trial pool for the network was empty for the whole session on 2026-11-30 (ET). "Remove Background" is not gated, so all cutouts are real live results; the PNG was taken from the result `<img>` blob (the same blob Download links to, per code) and marked `dom`. No file was obtained through Download.
  - Real-download rerun rows: /workspace/deep/RERUN-AFTER-RESET.md (#112).
- **Retest:**
  1. `cd /workspace/deep/tools-env`.
  2. `node px112-live.js corpus` (and `FF=1 SUF=-ff`, `WK=1 SUF=-wk`; `SPEC=R1-aim,Y1-logo` for a subset; `DEV="iPhone 13" SUF=-dev-iphone`; `WANT=1` accepts any pool state).
  3. `python3 ../112-rembg-work/scripts/baseline112.py u2netp u2net isnet-general-use`, then `analyze112.py` and `sheet112.py`.
  - Charging: `node px112-live.js download` right after the 7 PM ET (midnight UTC) reset. At 0: `node px112-live.js zero`.
  - Other: privacy, misc, px112-extra (model blocked / offline / throttled network), px112-cpu, px112-axe-loaded, px112-ctx (headed, Xvfb :97), kbd, share, drive, qb quickbuy (stops at the email dialog/Stripe), px112-sib (which pages load the remover).
- **Rules kept:** guest only, no card, no ad clicks, no API/MCP testing, no site changes. Stripe/OAuth IDs and device IDs are redacted.
- **Data sources:** AIM-500 (MIT release; photos remain their owners') and DIS5K (research benchmark) via Hugging Face `nobg/*` mirrors; scikit-image sample photos; everything else made up. Use for testing only.
