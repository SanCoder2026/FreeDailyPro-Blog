Sent: 2026-12-06 12:25 ET

# Test cases — #261 Volume Booster

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional Tool, 10/day, $1, $4.99. Confirmed from the strip and the page’s own `usage.check`. Premium $3 / $9.99 not on this page. PASS |
| 2 | Typo set | N/A — no typable number field. Chips +3/+6/+10/+15/+20 and a range slider −20 to +30, step 1. |
| 3 | File drop at remain 0 | WAV attaches, peak −33.1 dB and “room to add up to 32.8 dB” appear, no `usage.log`. PASS |
| 4 | Change volume at remain 0 | ffmpeg runs; “Volume changed” toast; After held back; Download gated with Day Pass; no boosted blob; strip stays at 0; no `usage.log`. Item (c) PASS. Same on Firefox. |
| 5 | Official Download | Visible but gated at remain 0. Not taken (keep-min). |
| 6 | Print at 0 | Guard quotes $1 (b PASS); Change volume, Reset, Share still visible (a P1) |
| 7 | Gain / limiter / formats / caps | In: `audio/*,video/*`. Out: same format (FAQ). Default +6 dB, limiter on (−0.3 dB). Predicted after −27.1 dB matched the reported after peak. Guest 50 / Pro 200 / drop 500 MB (P3). |
| 8 | Firefox | Remain 0; Change volume clicked; After held back; no `usage.log`. Item (c) PASS. Uses spent: 0. |
| 9 | Quick Buy | $1 day pass, email only, no card. PASS |
| 10 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 11 | axe | 0 violations. PASS |
| 12 | Locales | H1/controls English; ar 404; ja canonical hydrated to `/ja/…`. P2 |
| 13 | SEO / blog / YouTube | JSON-LD present including VideoObject (date matches). Blog 404 (9 FAIL). Walkthrough exists (10 PASS), mostly current, drop-zone 5 GB / audio-only stale (12 PARTIAL). FAQ accurate (11 PASS). |
| 14 | Charging | No pre-ffmpeg `logUsageNow()`, but After and Download are gated at 0. Item (c) PASS. Uses spent: 0. |
| 15 | Privacy | Chips, blurb, FAQ, and Details agree: in-browser, not uploaded. PASS |
