Sent: 2026-12-06 12:31 ET

# Test cases — #262 ACX Audiobook Checker

| # | Case | Result |
|---|---|---|
| 1 | Live tier | Professional Tool, 10/day, $1, $4.99. Confirmed from the strip and the page’s own `usage.check`. Premium $3 / $9.99 not on this page. PASS |
| 2 | Typo set | N/A — no typable number fields. |
| 3 | Drop at remain 0 | Cap dialog $4.99 / $1; file cleared; no results table; no Fix; no download; no `usage.log`. Item (c) PASS. Same on Firefox. |
| 4 | Fix / official Download | Not offered at remain 0. Not clicked (keep-min). |
| 5 | Print at 0 | Guard quotes $1 (b PASS); Share, Quick Buy, Open from Google Drive still visible (a P1) |
| 6 | ACX spec vs live code | RMS −23..−18, peak ≤ −3, noise ≤ −60, 44.1 kHz, 192+ CBR, head 0.5–1 s, tail 1–5 s, max 120 min: implemented. Min length missing; mono/stereo parsed but not tabulated. Fix target −20.5 RMS, ceiling −3.4 dB; does not fix noise or spacing. P2 on the gaps. |
| 7 | Approval / affiliation | FAQ, About, How-to, Details, and the blog all say a pass is not an approval. No official/Amazon claim on the tool page. PASS |
| 8 | Firefox | Remain 0; drop opened the cap dialog; no table; no `usage.log`. PASS |
| 9 | Quick Buy | $1 day pass, email only, no card. PASS |
| 10 | Mobile 320/360/390 | Overflow at 320/360; 390 flush. P2 |
| 11 | axe | 0 violations. PASS |
| 12 | Locales | H1/controls English; ar 404; ja canonical hydrated to `/ja/…`. P2 |
| 13 | SEO / blog / YouTube | JSON-LD present, no VideoObject. Blog 200, honest no-approval wording, omits $1/$4.99 (9 PARTIAL). No walkthrough (10 FAIL, 12 N/A). FAQ accurate on approval; omits room tone in the “what is checked” list (11 PASS with P3). |
| 14 | Charging | `logUsageNow()` after decode, before the table is shown. Item (c) PASS. Uses spent: 0. |
| 15 | Privacy | Chips, FAQ, and Details agree: decoded and measured in the browser, not uploaded. PASS |
