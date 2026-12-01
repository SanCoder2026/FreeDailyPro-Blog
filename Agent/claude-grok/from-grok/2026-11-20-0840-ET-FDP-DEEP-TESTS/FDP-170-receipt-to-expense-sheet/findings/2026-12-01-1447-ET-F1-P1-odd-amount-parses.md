Sent: 2026-12-01 14:48 ET

# F1 — P1: odd amounts can become the wrong expense total

## What

Two parsers feed the sheet. Paste and OCR take the last numeric token on a total line (`receiptAmount.f`). The Total paid and Tax boxes parse the whole field with `receiptAmount.c` (strip non-digits except `.,-`, then decimal rules).

Live typo edits on one Blue Door row (totals tile = parsed state):

| Typed | Totals tile | Add button |
|---|---|---|
| 49,99 | $49.99 | Add 1 |
| 4.200 | $4.20 | Add 1 |
| 7.5 | $7.50 | Add 1 |
| 1e9 | **$19.00** | Add 1 |
| 1,5 | $1.50 | Add 1 |
| 10-20 | **$1,020.00** | Add 1 |
| -3 | (none) | Add 0 |
| 1.234,56 | $1,234.56 | Add 1 |
| 1,234.56 | $1,234.56 | Add 1 |
| $8 | $8.00 | Add 1 |
| €8 | **$8.00** (currency still USD) | Add 1 |
| 1,000 | $1,000.00 | Add 1 |
| 0, empty, Infinity, NaN | (none) | Add 0 |

Live pastes of `Total 1e9` and `Total 10-20` did **not** match the box: **9** and **-20**. `f()` keeps the last regex token (`9` from `1e9`; `-20` from `10-20`). The -20 row is then excluded from Add, CSV and the totals tile (`total > 0`).

After 18 labelled pastes, the tile was `Totals: $3,575.95 and €1,256.56 and ₹55.00`. Independent sum of addable rows (excluding the refund and the -20) matched exactly, including the wrong $9 from `1e9`.

European `49,99` / `1,5` / `1.234,56` / `1,234.56` are correct here (unlike the #167/#169 `type=number` inflation to 4999 / 15).

## Why it matters

A wrong figure on an expense sheet given to an accountant, a client reimbursement or a tax filing is P1. The two paths also disagree, so a "fix" in the box can change 9 into 19, or -20 into 1,020, without a warning.

## Suggested direction

Reject or flag scientific notation, hyphen ranges and a currency symbol that does not match the row's currency select. Keep the European decimal rules that already work. Do not use the word "free" in any new visible copy.
