Sent: 2026-11-30 06:51 ET

Sent: 2026-11-30 06:51 ET

# FDP-115 powerpoint-to-gif: how to use this package

- Start with REPORT (intent, headline, 22 checks, fidelity, GIF file, inputs, trial), then PRIORITIES (fix order) and findings/.
- REPRODUCE gives click-by-click steps; test-cases lists all 49 live cases plus analysis/page checks.
- **Sim/dom:** the Professional pool was empty for every fresh profile (10/10). Making a GIF does not take a use, so every GIF in evidence/results/*/dom is the real output, taken from the on-page result image; its bytes equal the Download blob. No real download was possible, so charging per page load is desk-only. Rerun rows: /workspace/deep/RERUN-AFTER-RESET.md (#115). Sign-in rows: SIGNIN-NEEDED.md (#115).
- Evidence: evidence/results/<run>/result.json (settings, on-screen text, stages, image facts, dialogs, network), dom/*.gif (outputs), shots/ (JPEG); evidence/analysis: cmp-*.png (LibreOffice left, GIF right), K01-colour-bug.png, W01-fonts-engines.png, gifinfo-all.jsonl, slides-all.json, targets.md, gifplay.json, palette/ (local ffmpeg reproduction and fix); matrix/; blog/ (page text of the tool, siblings, category, pricing); page/ (HTML and JS as fetched).
- Excluded for size: MANIFEST-excluded.json (the 87 MB deck from #114, large shared JS bundles, LibreOffice PDFs).
- Retest: `cd /workspace/deep/tools-env && node px115-live.js ../115-ppt-gif-work/scripts/cases-main.json main` (also `cases-colour2.json`, `cases-engines.json` with `FF=1` / `WK=1` / `DEV="iPhone 13"` / `DEV="Pixel 7"`), then `python3 scripts/gifinfo115.py live/*/dom/*.gif` and `scripts/gifslides115.py`.
- No sign-in, no payment, no ads clicked, no site or repo changes. deviceId and Stripe values redacted.
