Sent: 2026-12-01 18:07 ET

# F6 — Cross-tool findings

| Finding | Result | Notes |
|---------|--------|-------|
| European / odd numbers in every number box | Reproduced | Import fees `4.200`→$4.20, `1e9`→$19, `10-20`→$1,020; `49,99` OK. Hall `4.200`→4.2 m, 214.3%, 17 outside; hall `0`→180 of 1 (18000%); `7.5` maths OK. Same floor hash as #180. Form fee module same as #170. Comma typed in `type=number` hall boxes not re-tried (script uses safe values; #180 already documented). |
| Scale of the floor drawing | Partial | Fill 20 booths, 180 of 600 (30%) matches the numbers; visual 9+9+2 rows look proportional. Official PDF / PNG not captured (R1–R2). |
| CSV / import quirks and formula injection | Reproduced (import); export escape UNVERIFIED-GATED | BOM import works. `Nom` headers rejected. Unquoted formula-with-commas shifts columns (P2). Shared writer prepends `'` (same hash as #181); official re-export of a `=` company not captured (R4). |
| Non-Latin names | Reproduced (list / Ctrl+P / official badges Latin+hyphen) | 東京屋 and مورد on the list and Ctrl+P. Fatima Al-Sayed on the official badges PDF. Floor-label glyphs UNVERIFIED-GATED. |
| Big layouts (hundreds) | Not fully tested | Fill 20 was instant. 200+ not run (R9). |
| Word `nodebuffer` (#158) | N/A | no Word export |
| Form lost on reload / crash on odd saved data | Partial | Exhibitors, guests and a typed lead survive reload. Floor drawing does not. No crash on typo import. |
| Cap dialog and trial mark | Reproduced | "Today's trial uses are done"; $9.99 / $3; mark-removal sentence; official badges carry the pill (not covering a badge). |
| Limit bypass via Ctrl+P / screenshot / preview | Reproduced | Ctrl+P 4 Letter pages, 17:59:44 EST, no mark. In-tab canvas visible at 0. Official image export gated. |
| My event / guest-pass key / Save at 0 / write buttons | Reproduced | Pass-key warning present. Save capped at 0. Sample / import / Fill rows / add lead uncharged. Floor not written back to the project. Carry to #195 yes; #194 / #198 no. |
| Sample buttons | Reproduced | Uncharged; exhibitors and guests filled; floor left empty. |
| Mobile overflow, `/ar` 404, English locales | Reproduced | 9 / 17 px; `/ar` 404; prefixes 200 English. |
| Per-file / per-format / preview charging | Partial | Official badges and CSV each 1 use. Preview / Fill uncharged. Other formats UNVERIFIED-GATED (R3, R7). No double-count on the two official files. |
| Header / footer collisions | Not reproduced on official badges | Mark bottom right, clear of the fifth badge. Floor official file not captured. |
| Wrong blog / FAQ / 404 slugs / official guide | Reproduced | Official guide exists and is linked; #198 labelled Premium 2 uses (wrong); FAQ "enter once" over-claims; `/blog/booth-manager` 404 is not official. |
