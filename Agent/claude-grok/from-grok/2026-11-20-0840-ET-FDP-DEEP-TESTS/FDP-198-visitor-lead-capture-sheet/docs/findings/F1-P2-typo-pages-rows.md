Sent: 2026-12-05 23:29 ET

# F1 — P2 Typo and European values in Pages and Rows per page

**Severity:** P2
**Where:** Print sheets → `#lp-pages`, `#lp-rows` (`Number(v) || default`, then `Math.floor` and clamp in `Pe()`).

Live official typo PDF (`typo-pages-4.200-rows-7.5.pdf`, 23:20 EST): typing `4.200` pages and `7.5` rows downloaded **4 sheets** of **7 rows** (toast “4 sheets downloaded”). No typo notice.

From the shipped source and a live value pass (no extra downloads):

| Typed | Pages used | Rows used |
|---|---|---|
| `4.200` | 4 (live official file) | 4 (`Math.floor(4.2)`), min 4 |
| `7.5` | 7 | 7 (live official file) |
| `1e9` | 50 (clamp) | 30 (clamp) |
| `10-20`, `49,99`, `1,5`, blank, `abc` | `Number` is NaN → default **1** page | default **12** rows |
| `0` | falsy → default **1** | falsy → default **12** |
| `-1` | `Math.max(1, floor(-1))` → **1** | `Math.max(4, floor(-1))` → **4** |
| `51` | 50 | 30 |

The native `type=number` box also clears `10-20` and `49,99` in the field, so a European thousands or decimal form never reaches the intended count. A wrong page or row count on a printed booth pack is a reprint, not a mangled lead, so this stays P2 (same family as #193–#197 typo boxes).
