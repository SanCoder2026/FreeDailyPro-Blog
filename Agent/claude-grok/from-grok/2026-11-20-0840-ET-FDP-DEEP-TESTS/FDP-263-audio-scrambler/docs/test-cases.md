Sent: 2026-12-06 12:35 ET

# Test cases — #263 Audio Scrambler

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional Tool, 10/day, $1, $4.99. Confirmed from the strip and the page’s own `usage.check`. Premium $3 / $9.99 not on this page. PASS |
| 2 | Typo set | N/A — no typable number field. Slider −8 to +8, step 1, default −3, plus six presets. |
| 3 | Drop at remain 0 | File attaches, presets and Disguise Voice / Preview 8 s appear, no `usage.log`. PASS |
| 4 | Disguise Voice at remain 0 | ffmpeg runs; “Voice disguised!” toast; After held back; Download gated with Day Pass; no disguised blob; strip stays at 0; no `usage.log`. Item (c) PASS. Same on Firefox. |
| 5 | Official Download / Preview 8 s | Download visible but gated. Neither taken (keep-min). |
| 6 | Print at 0 | Guard quotes $1 (b PASS); Share, Drive, YouTube play control still visible (a P1) |
| 7 | What “scramble” does | Pitch shift only (asetrate+atempo). Not shuffle, reverse, key, or encryption. No unscramble control; inverse pitch undoes it (FAQ honest). English copy PASS; name / de-es-pt H1s P2. |
| 8 | Firefox | Remain 0; Disguise Voice clicked; After held back; no `usage.log`. PASS |
| 9 | Quick Buy | $1 day pass, email only, no card. PASS |
| 10 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 11 | axe | 0 violations. PASS |
| 12 | Locales | H1 translated (de Verschlüsseler / es-pt Codificador overclaim); blurb English; ar 404; ja canonical hydrated. P2 |
| 13 | SEO / blog / YouTube | JSON-LD present including VideoObject (date stale). Blog 200, honest, no prices (9 PARTIAL). Walkthrough exists (10 PASS) but stale “free” UI (12 PARTIAL). FAQ excellent (11 PASS). |
| 14 | Charging | No pre-ffmpeg `logUsageNow()`, but After and Download are gated at 0. Item (c) PASS. Uses spent: 0. |
| 15 | Privacy | Chips, FAQ, and Details agree: in-browser, not uploaded. English honesty about disguise vs protection PASS. |
