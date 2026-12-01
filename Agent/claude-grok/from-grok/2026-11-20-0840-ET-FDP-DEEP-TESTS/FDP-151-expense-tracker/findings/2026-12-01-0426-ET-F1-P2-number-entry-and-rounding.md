Sent: 2026-12-01 04:27 ET

# F1 · P2 · Amounts, tax % and budget: misread numbers are saved without a message

**Where:** the entry row (Amount, Tax %) and Budget (optional). All three are `type=number` boxes. The code reads them with `Number()` and rounds with `Math.round(x*100)/100`.

**Evidence:** `live/side/typed.json` (typed with the keyboard, as a person would), plus `live/sim-TAX`, `analysis/ana151.json`. Screenshot: `live/side/typed.png`.

| typed | box shows | saved as | message |
|---|---|---|---|
| `1.234,56` | 1.23456 | **1.23** | none |
| `1,5` | 15 | **15.00** | none |
| `€50` | 50 | 50.00 | none (euro sign dropped silently) |
| `1e3` | 1e3 | 1,000.00 | none |
| `0.004` | 0.004 | **0.00, kept as an entry** (the check says "above zero", but the rounded value is 0) | none |
| `1.005` | 1.005 | **1.00** (half-up gives 1.01) | none |
| `99999999999` | same | 99,999,999,999.00 | none |
| `-20` | -20 | rejected | "Amount cannot be negative…" ✔ |
| Tax `150`, `-5`, `100` | same | **tax silently dropped** (only 0–100 exclusive accepted) | none |
| Tax `8,25` | 825 | **tax silently dropped** | none |
| Budget `2.000,50` | 2.00050 | **$2.00 budget** → "Over Budget By" | none |

- **Rounding:** in the TAX case the page total is $1,524.19 and the independent Decimal half-up total is $1,524.20. The 1-cent difference is the `1.005` line, because the binary float 1.005×100 = 100.4999…. The per-line tax maths matched on all 10 lines, and on 500 and 2,000 rows (see F10).
- **Why it matters:** an expense ledger is copied from receipts. A European user typing "1.234,56" records €1.23 with no warning. A mistyped tax rate silently becomes "no tax", so the total no longer matches the card statement, which is the problem the page's own tip warns about.

**Suggested fix:**
- Use a text box with `inputMode="decimal"` and the shared locale-aware parser (`useProject` already has one that reads "1.234,56" and "1,5" correctly). Show the parsed value next to the box.
- Reject amounts that round to 0.00.
- Show an error for a tax % outside 0–100 instead of dropping it.
- Round with a decimal-safe half-up (for example `Math.round((x+Number.EPSILON)*100)/100`, or integer cents).
- Cap the amount at a sane maximum.
