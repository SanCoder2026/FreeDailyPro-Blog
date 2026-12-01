Sent: 2026-12-01 13:56 ET

# F6 — Cross-tool findings (reproduced / not reproduced / N/A)

Checked on Event Profit Ledger (live + code + sim-module). Times are America/New_York.

| item | result | notes |
|---|---|---|
| European / odd number misreads (`49,99`→4999, `4.200`, `7.5`, `1e9`, `1,5`, `10-20`, negatives, `$`, `%`) | **Reproduced** on the three on-page boxes (**F1**, P1) | Per-head $1.00 from `49,99`. `10-20` refused. Project Open uses a different parser (`1,5` planned → $1.50). Totals come from project amounts, not these boxes. |
| Currency symbols other than $ treated as dollars | **N/A / not on this form** | No currency box here; other-currency **lines** are skipped (live EUR notice). Format uses `Intl` with the project currency. |
| Date / time misreads; UTC today; import of bare `5:30` | **N/A** | No date or time boxes; no schedule CSV import. |
| Non-Latin dropped or drawn as images | **Reproduced in the PDF** (sim) | Preview keeps チケット / 会場 東京 / 東京サミット. Sim PDF drops CJK and emoji (no images). File names are fixed (`event-profit-and-loss.*`). |
| Long text / many rows | **Not a failure** (sim) | 80 lines paginated on 5 Letter pages. |
| Word `nodebuffer` (#158) | **N/A** | No Word button. Font helper still mentions a Word file (F3). |
| Form lost on reload; crash on odd data | **Partial** | Project persists in the tab; heads/price/capacity do not (F5). Odd Open does not crash. |
| Cap dialog; trial mark; sign-in-name exemption | **Partial** | 10-use Professional sentence, mark on PDFs and images (fits this PDF tool). Real trial stamp UNVERIFIED-GATED. No exemption word on this slug. |
| Mark badge covering page number / footer / last row | **UNVERIFIED-GATED** | No real trial PDF. Sim has no mark and an empty metadata title. |
| Ctrl+P / preview bypass | **Reproduced** | Ctrl+P at 0 printed the full sample statement (2 pages). Preview uncharged. |
| Project bar, pass-key warning, carry, #163 finance overwrite, Save at 0 | **Carry and bar reproduced; #163 overwrite not reproduced; Save locked at 0** | Sample offsite + pass-key warning. Zelda Harbor project carried to Budget Planner, Closure Report, Profit & Expense Manager, Event Tax Summary, Expense Tracker, Receipt to Expense Sheet. Event Suite home did not show the bar in this pass. Expense line amounts unchanged after Open; `project.finance` sanitised to the default object. Save locked at 0. Whether Save costs a use with uses remaining is UNVERIFIED-GATED. |
| Sample | **Reproduced (works)** | Sample offsite: $5,000.00 / $2,121.70 / $2,878.30 (57.6%), tax $161.70, per head at 5 guests exact. |
| Mobile overflow, /ar 404, English locale pages | **Reproduced** (F5) | |
| Per-file / per-format charging; preview charged | **UNVERIFIED-GATED** with uses | At 0, Copy, PDF, CSV, Excel and Save are locked. Preview / sample / Open uncharged. |
| Header / footer collisions | **UNVERIFIED-GATED** on a real PDF | Sim PDF has no footer mark. Ctrl+P is the web page. |
| Wrong blog / FAQ about charging, formats, Premium vs Professional | **Reproduced** (**F4**) | Blog: "Copying costs nothing" and "Premium Application, 2 trial uses a day." Live: Professional, 10 uses; Copy gated. How-to omits Excel. |

The official sample's $2,121.70 cost and unlabelled-tax issue from #165 **is labelled here** ("Tax paid on costs: $161.70"). Same `statementOps` / `budgetOps` as Event Closure Report Maker and Event Report Generator.
