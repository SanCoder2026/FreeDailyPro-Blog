Sent: 2026-12-01 12:55 ET

# F1 · P1 · Amounts are misread or silently changed in every number box, and the wrong figures reach the tiles, Excel and CSV · 2026-12-01 12:54 ET

**Verified on the real page** (`live/dom/dom.json`, `live/de/de.json`). Also checked with the site's own number reader (`useProject` `p`, sim, 38 inputs) and independently (`analysis/independent-check.json`). Downloads are built from the same stored numbers, so the real Excel/CSV carry the same values (`live/charge/`).

| box | typed | site used | a person meant |
|---|---|---|---|
| Planned (Venue) | `4.200` | **4.2** (Planned tile $17,504.20) | 4,200 (EUR style) |
| Planned | `€1.500` | **1.5** | 1,500 |
| Planned | `12.345` | **12.35** | 12,345 (EUR style) |
| Planned | `1e9` | **19** | refuse |
| Planned | `10-20` | **1,020** | refuse (a range) |
| Planned | `$1.2M` | **1.2** | 1,200,000 or refuse |
| Planned | `-500` | **0**, without a word | refuse with a message |
| Planned | `abc` | box still shows "abc"; 0 used | refuse with a message |
| Total budget (German browser, EUR) | `25.000` | **€25.00** split into 8 lines (Venue €7.50, Catering €7.50, …) | €25,000 |
| Planned (German browser) | `1.500` | **1.5** | 1,500 |
| Expense amount | `1.250` (German) | **€1.25** | 1,250 |
| Expense amount | `4.200` / `1e9` / `10-20` / `€1.500` | 4.20 / 19 / 1,020 / 1.50 | refuse or read right |
| Import budget CSV | `"4.200"`, `1e9`, `10-20`, `-300` | 4.2, 19, 1,020, **-300**; toast "6 budget lines imported." with no warning | warnings |

**What is right:** `49,99` → 49.99; `1.234,56` → 1234.56; `4.200,00` → 4,200; `1 500,50` → 1500.5; `25,000` and `7,500` → 25,000 / 7,500; `(300)` and `−500` are read as negative; expenses refuse `-50`, `0` and `abc` ("Add a description and an amount above zero.").

**Why P1:** a German, French or Spanish planner (the page offers EUR, CHF, SEK, PLN, BRL …) who types `25.000` gets a €25 budget. The tiles, the red/green flags, the Excel and the CSV all show the wrong figure. Nothing on the page says the number was read differently, apart from the box showing "4.2" after Enter. Same pattern as #158/#160/#161.

**Fix (Intent / Outcome):**
- read a single dot followed by exactly 3 digits as thousands when the currency or browser language uses dot thousands, or ask;
- refuse exponents, ranges, fractions, "M/k" shorthand and negative planned amounts with a short message next to the box;
- show "Read as €4,200.00" under the box;
- the CSV import lists every changed or refused value.
