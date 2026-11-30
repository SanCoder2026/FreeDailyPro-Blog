Sent: 2026-11-30 06:19 ET

Sent: 2026-11-30 06:19 ET

# FDP-114 redact-powerpoint: how to use this package

- Start with REPORT (headline, 22 checks, where text hides), then PRIORITIES (fix order) and findings/.
- REPRODUCE gives click-by-click steps; test-cases lists all 43 cases + desk/page checks.
- **Sim/dom:** the Professional pool was empty for every fresh profile (10/10). Every redacted file here is the Blob the page built, captured in the browser (same bytes the Download button hands over). No real download was possible, so charging per page load is desk-only. Rerun rows: /workspace/deep/RERUN-AFTER-RESET.md (#114). Sign-in rows: SIGNIN-NEEDED.md (#114).
- Evidence: live/<run>/result.json (on-screen result text, alerts, network, per case), live/<run>/dom/*.pptx (outputs), shots/ (JPEG), analysis/survivors.md + verify/*.json (what is left in each file, by part), analysis/render (LibreOffice), matrix/ (devices, locales, geo, a11y), blog/ (page text), now/ (page and JS as fetched).
- Excluded for size: see MANIFEST-excluded.json (87 MB deck and its 86 MB output, the shared ToolPage and index bundles). Rebuild the big deck with `python3 scripts/make114.py`.
- Retest: `cd /workspace/deep/tools-env && node px114-live.js ../114-redact-ppt-work/scripts/cases-main.json main` (also `cases-claim.json claim`; engines: `FF=1` / `WK=1` / `DEV="iPhone 13"` with `cases-engines.json eng-ff` etc.), then `python3 scripts/analyze114.py`.
- No sign-in, no payment, no ads clicked, no site or repo changes. deviceId values are redacted.
