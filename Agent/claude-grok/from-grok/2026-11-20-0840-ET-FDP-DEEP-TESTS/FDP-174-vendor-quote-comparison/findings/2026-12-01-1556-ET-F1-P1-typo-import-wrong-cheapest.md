Sent: 2026-12-01 15:57 ET

# F1 — Typo and import amounts invent the wrong price and the wrong cheapest quote (P1)

**Result:** reproduced live (form typo in DOM; import typo in DOM; parsers ported in `independent_check.py`). Same class as #167/#169/#170 amount typo, with a different parser and a worse import path.

The Add-quote box uses `numberInput.p` (`m`): it strips `$€£¥₹` and a trailing `%`, then parses European or US grouping. `1e9` and `10-20` are rejected. CSV import uses a different function `N` in `useProject`: it **strips every non-digit/comma/dot**, so letters and hyphens disappear.

Live form results:

| Typed | Stored / shown |
|---|---|
| 49,99 | $49.99 (correct European decimal) |
| 1,5 | $1.50 (correct) |
| 1.234,56 / 1,234.56 / $1,250.50 | $1,234.56 / $1,250.50 (correct) |
| **4.200** | **$4.20** (European thousands 4,200 would be wrong) |
| **€100** / **£50.5** | **$100.00** / **$50.50** (symbol dropped, project currency USD) |
| 1e9 / 10-20 | Rejected: "is not a number" |
| -3 | "The amount can't be negative." |
| 0 | $0.00, allowed (can become cheapest) |

Live import of `fixtures/import-rich.csv`: toast "5 quotes imported, 1 row skipped, 3 warnings." 東京弁当 `4.200` → **$4.20, marked cheapest**. Nom Test `1e9` → **$19.00**. Range Bid `10-20` → **$1,020.00**. Header: "Cheapest $4.20, spread $1,246.30." That is a wrong winner.

The official rich comparison (typed amounts already stored as numbers in the project file) ranked correctly: lowest 3800, spread 400, ties on 東京弁当 and José García.

**Fix:** parse import with the same rules as the form (reject `1e9` and ranges); confirm or reject ambiguous `4.200` / foreign currency symbols; do not digit-strip.
