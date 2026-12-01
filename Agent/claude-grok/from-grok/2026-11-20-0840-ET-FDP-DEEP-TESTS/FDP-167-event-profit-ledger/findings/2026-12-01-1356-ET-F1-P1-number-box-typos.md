Sent: 2026-12-01 13:56 ET

# F1 — P1: Heads, ticket price and capacity misread European and odd numbers

**Severity: P1.** The three numeric boxes on this page (`Heads for per-head figures`, `Ticket price`, `Capacity`) are `type=number`. In a US-English browser they strip commas (and some symbols), so a typo or a European decimal writes the **wrong head count or ticket price** into the statement. Per-head figures are part of the preview and would be in Copy / PDF / CSV. A wrong figure on a statement handed to a client, sponsor or board is P1. Same family as #158 / #160 / #161 / #163 / #164 / #166.

## Live (official sample, income $5,000.00, America/New_York, 2026-12-01 13:56 ET)

| typed | box shows | what the statement did |
|---|---|---|
| (empty) | empty | falls back to 5 guest heads; per head income **$1,000.00**, cost $424.34, profit $575.66 (correct) |
| `7.5` | 7.5 | floored to 7 heads; per head income **$714.29** |
| `4.200` | 4.200 | `Number("4.200")` then `Math.floor` → 4 heads; per head income **$1,250.00** (a European thousands grouping 4.200 meaning 4,200 would also be wrong) |
| `1e9` | 1e9 | 1,000,000,000 heads; per head income **$0.00** |
| `1,5` | **15** | 15 heads; per head income **$333.33** (not 1.5) |
| `49,99` | **4999** | 4,999 heads; per head income **$1.00** |
| `10-20` | (empty) | refused; falls back to the 5 guest heads (safe) |
| `-3` / `0` | -3 / 0 | `Math.max(0, floor(n))` → 0 heads; no per-head line (safe) |
| `50%` / `$50` | 50 | symbol stripped; 50 heads; per head **$100.00** |

The same comma-strip happens in **Ticket price** and **Capacity** (`1,5`→15, `49,99`→4999, `$50`/`50%`→50, `1e9` kept). Break-even uses `Number(price)` and `Math.floor(capacity)`. On the official sample, "Fees" $5,000 already covered the $4,600 fixed-cost base, so tickets needed stayed 0 even at a typo price. On a costs-only project, price `49,99` → 4,999 would change tickets needed from 93 (at 49.99) to 1. The **per-head typo is visible on the live sample** and is enough for P1.

`10-20` is refused. Totals (income / costs / profit) are not computed from these boxes, only heads, per-head, and break-even.

Project Open uses a different parser (`useProject` `N()`), which can read `1,5` as 1.50 on budget lines. The typo is specific to these three on-page boxes.

## Suggested fix (not visible copy)
Parse the boxes with the same number helper as project import (accept `1,5` and `49,99` as decimals, or refuse them with a short message). Reject `1e9`, negatives for heads/price/capacity, and bare `%` / currency leftovers, or cap heads to a sane range. Keep empty heads as "use the guest list."

## Evidence
- `live/dom/dom.json` → `typo.heads`, `typo.price`, `typo.cap`
- `now/js/EventProfitLedger.pretty.js` (`Number(m)`, `Math.floor` for heads; `he()` for break-even)
