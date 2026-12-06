Sent: 2026-12-06 03:33 ET

Sent: 2026-12-06 03:33 ET (America/New_York)

# FDP-207 Book Spine and Cover Size Calculator — test cases

Live URL: https://www.freedailypro.com/tool/book-spine-calculator
Professional, 10/day, $1 / $4.99. Guest only. TZ=America/New_York.
Scripts: `scripts/px207.js`, `scripts/px207-followup.js`.

| ID | Input | Steps | Expected | Live 6 Dec 2026 |
|---|---|---|---|---|
| TC-01 | Defaults | Open the tool | KDP, 6×9, 300 pages, white 0.002252, bleed 0.125, spine 0.676 in, wrap 12.926×9.250, 3878×2775 px | PASS |
| TC-02 | Firefox same defaults | Open in Firefox | Same numbers | PASS (remain 0) |
| TC-03 | 234 pp 6×9 white | Set pages 234 | Spine 0.527 in, wrap 12.777×9.250 (matches #206 factor; #206 showed 0.53) | PASS |
| TC-04 | 234 pp 6×9 cream | Paper cream | Spine 0.585 in ( #206 showed 0.58 ) | PASS |
| TC-05 | Blog 220 / 5.5×8.5 / premium | Set those fields | 0.516 in, 11.766×8.750, 3530×2625 | PASS |
| TC-06 | Blog 60 / standard color | Set those fields | Spine 0.135 in and under-79 warning | PASS |
| TC-07 | Pages 78 / 79 / 80, KDP white 6×9 | Change page count | 78 warns under 79 (spine 0.176); 79 silent (0.178); 80 silent (0.180) | FAIL vs “more than 79” / Cover Creator 80; matches `pages < 79` |
| TC-08 | Pages 23 / 24, KDP white 6×9 | Change page count | 23: at least 24 cannot be printed, plus under-79; 24: min warning gone | PASS for paper-type min |
| TC-09 | 8.5×11 white 672 | Set trim and pages | Wrap 18.763×11.250, 5629×3375, no max warning | FAIL (KDP max 590) |
| TC-10 | 8.5×8.5 white 600 | Set trim and pages | Spine 1.351, no max warning | FAIL (KDP max 590) |
| TC-11 | Odd 301 pages | Set pages 301 | Odd-page warning; result still shown | PASS |
| TC-12 | Typo set | Native-set pages to `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`, `0` | All rejected (whole number, >2000, or not a number) | PASS |
| TC-13 | Lulu 300 / 6×9 / white | Platform Lulu | Official spine 0.736 in, wrap 12.986×9.25 | FAIL — live 0.676 / 12.926, allowance 0 |
| TC-14 | IngramSpark 300 / 6×9 / white | Platform IngramSpark | Planning estimate; compare with official generator | PARTIAL — live 0.676, KDP factor, no Ingram-specific warning |
| TC-15 | Copy / PDF / PNG / SVG at remain 0 | Click each, dismiss dialog | Cap dialog, no file, remain stays 0 | PASS |
| TC-16 | Save book project at remain 0 | Click Save book project | File downloads; remain stays 0; no usage.log | Observed (unmetered). Policy: owner question |
| TC-17 | Ctrl+P at remain 0 | Synthesize print shortcut | Cap dialog | FAIL — no dialog, no Print button |
| TC-18 | One use per visit + same-file re-download | Remain ≥ 1; unique PDF; click again | First click −1 use; same file uncharged | UNVERIFIED-GATED |
| TC-19 | Official PDF size and trial mark | Remain ≥ 1; download PDF; measure page and mark | Page 12.9256×9.25 in; mark outside 0.25 in unsafe zone | UNVERIFIED-GATED; code puts mark ~0.069 in inside trim |
| TC-20 | Quick Buy | Click Quick Buy | Email modal; no card; stay on the tool | PASS (stopped) |
| TC-21 | Mobile 320 / 360 / 390 | Open at those widths | Result still 0.676 / 12.926; no harmful overflow | PARTIAL (overflow 9 / 17 / 0) |
| TC-22 | Locales es / ar / fr | Open `/es`, `/ar`, `/fr` URLs | Localized body, or 404 only if not in hreflang | PARTIAL (`lang` set, body English; `/ar` 404) |
| TC-23 | FAQ / blog | Recompute worked examples | Match live tool | PASS |
| TC-24 | Privacy | Watch POSTs while changing numbers | No manuscript/project upload; first-party funnel/insight only | PASS |
| TC-25 | axe wcag2a/aa | Desktop and 390 | No serious/critical | PARTIAL (desktop clean; 390 two color-contrast) |
| TC-26 | logUsageNow + ToolPage download | Remain ≥ 1; first PDF; count usage.log | One POST | UNVERIFIED-GATED (code risk) |
