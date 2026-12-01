Sent: 2026-12-01 15:15 ET

# F5 (P3) — Locales stay in English, `/ar` 404, gap-threshold typos

## Locales
hreflang lists en, es, pt, fr, de, ja, hi, zh, ko, id, x-default (no `ar`). `/ar/tool/run-of-show-cue-sheet` returns **404** ("Hmm, we couldn't find that page"). Official locale URLs return 200 with `html lang` set (de, es, …) but the **H1 stays "Run-of-Show Cue Sheet"** and the chrome stays English ("Where the programme comes from", "Type it here", "Flag gaps…", often "Download cue sheet"). Same pattern as #163–#171. The official matrix recorded **9 px of horizontal overflow on iPhone SE** (viewport 320, scrollWidth 329; culprit a button at right=329). Other devices in the matrix did not overflow. A 3 px overflow on the Japanese desktop locale (1369 vs 1366) is negligible. Ads did not overlap the key controls (`overlapsAfter` empty). Accessible names collide: Playwright `getByLabel('Day')` also matches Quick Buy ('$1 day pass').

## Gap box typo (not the #163–#169 P1 inflation)
"Flag gaps longer than (minutes)" is a **text** input, `inputMode=numeric`, parsed as `Math.max(5, Math.min(600, Math.floor(Number(p)) || 60))`. Live tiles on a 19-item typed programme:

| Typed | Threshold used | Long gaps |
|---|---|---|
| 60 (default) | 60 | 3 |
| 4.200 | 5 | 7 |
| 7.5 | 7 | 7 |
| 1e9, 601 | 600 | 0 |
| 1,5 / 49,99 / 10-20 / 0 / empty | 60 (NaN or 0 → 60) | 3 |
| -3, 4 | 5 | 7 |

`49,99` does **not** become 4999. The typo only changes which gaps are flagged (and printed as "gap of …"). Still silent. Suggested change: `type=number` min=5 max=600, or reject non-integers with a message.

## Other
Day is `type=date`. Default on 1 Dec 2026 at 15:08 ET was `2026-12-01` (local today, not a UTC-ahead day). The 80-line paste did not crash; hours 24+ were skipped ("Skipped 48 lines…").
