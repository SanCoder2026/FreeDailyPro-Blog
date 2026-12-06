Sent: 2026-12-06 02:22 ET

Sent: 2026-12-06 02:20 ET (America/New_York)

# Test cases — FDP-FIX-RETEST-198-BADGE

Reusable cases for Claude or a later retest. Scripts: `scripts/px198-consent.js`, `scripts/px198-follow.js`, `scripts/px-badge.js`, `scripts/measure-badge.py`. Run with `NODE_PATH=/workspace/deep/tools-env/node_modules` and `TZ=America/New_York`.

| ID | Input | Steps | Expected |
|---|---|---|---|
| TC-198-JS | Live tool URL | Capture `VisitorLeadCaptureSheet-*.js`, `leadOps-*.js`, `csvParse-*.js`; sha256 vs 5 Dec pack | Consent-era chunks on the UI and leadOps; csvParse may stay `csvParse-eP1CzDn2.js` / sha256 `f5e90a378be3f3a87927e14fcacd57ecebc23e99f3901da581176c3e970fc70e` |
| TC-198-BLOCK | Empty list, consent unchecked, name + email filled | Click Add lead | Total stays 0; toast “Tick the box to confirm the visitor agreed to share their details.” |
| TC-198-TEXT | Consent control | Read the label | Verbatim: “I agree to share my details with the event host” (`lc-consent`) |
| TC-198-ADD | Consent ticked | Add a normal lead | Total 1; sessionStorage `consent: true` |
| TC-198-RELOAD | Leads in sessionStorage | Reload | Same total; consent flags still present |
| TC-198-CSV | Remain ≥ 1, consented leads plus `'=1+2` / `=cmd` / `+SUM(1)` / `@cmd`, plus one no-consent seeded lead | Download CSV; then Download again | Header includes Consent; values `yes` or empty; Captured is the timestamp; formula cells prefixed with `'`; unique charges one use; re-download uncharged and identical |
| TC-198-CAP | Remain 0, at least one lead | Download CSV | No file; cap dialog; remain 0→0 |
| TC-198-PRIVACY | Leads with emails / Unicode / injection strings | Record POSTs | No lead fields in POST bodies or URLs |
| TC-198-MOBILE | Viewports 320, 360, 390 | Open the form | Consent and Add lead visible; no overflowing controls |
| TC-198-IMPORT | Page scan for `input[type=file]` | Look for CSV import | Live 6 Dec: none (N/A) |
| TC-200-6X9-BADGE | Remain ≥ 1 Professional guest (hunt; pool flickers 0/10) | Make + official Download, 6×9 24 pp; measure badge | Must clear 0.25 in outside/top/bottom and 0.375 in gutter on recto and verso. Live: **fails** (right 0.2256, bottom 0.1928; verso gutter 0.2256) |
| TC-200-LETTER-BADGE | Same, trim 8.5×11 | Official Download + measure | Live: clears 0.25; verso gutter 0.3072 **fails** 0.375 |
| TC-200-SQUARE-BADGE | Same, trim 8.5×8.5 | Official Download + measure | Same numbers as letter for right/bottom/gutter |
| TC-200-REDL | Same file as a unique official Download | Download PDF again | Uncharged; byte-identical. Live: yes on all three trims |
| TC-201-BADGE | Premium guest remain ≥ 1 | Official Download at trade6x9, letter, square8_5x8_5; measure; re-download | Live hunt: UNVERIFIED-GATED (16 guests at 0/2) |
