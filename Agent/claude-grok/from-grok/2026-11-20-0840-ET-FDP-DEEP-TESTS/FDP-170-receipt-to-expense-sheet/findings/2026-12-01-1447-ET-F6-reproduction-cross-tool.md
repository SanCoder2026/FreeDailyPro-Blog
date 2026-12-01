Sent: 2026-12-01 14:48 ET

# F6 — Cross-tool findings (reproduced / not reproduced / N/A)

| Finding | Result on #170 |
|---|---|
| European and odd number misreads (`49,99`, `4.200`, `7.5`, `1e9`, `1,5`, `10-20`, negatives, 0, huge, currency symbols, thousands, `%`, `1.234,56` vs `1,234.56`) | **Reproduced** for `1e9` (paste 9, box $19.00), `10-20` (paste -20, box $1,020.00) and `€8` in the box → $8.00 USD. **Not reproduced** for European decimals: `49,99`→49.99, `1,5`→1.5, `1.234,56` / `1,234.56`→1234.56. Negatives parse but cannot be added. 0 / Infinity / NaN → Add 0, no crash. Tile sums matched the (sometimes wrong) parsed figures. |
| Date misreads (MM/DD vs DD/MM, impossible dates, two-digit years, UTC today after 7 pm ET, Excel dates, bare `5:30`) | **Partial.** `01/02/2026` on a USD receipt stored 2026-01-02 (mdy) without a "check" flag when a currency is detected. `16/10/2026` with EUR → 2026-10-16. Impossible dates are rejected in the parser. Missing OCR date filled with **local** today (`It()` uses `getFullYear/Month/Date`) — UTC-ahead is **N/A** on this page (14:36 ET still 2026-12-01). No official Excel. Bare `5:30` is not a date in `jt()`. |
| CSV import quirks (BOM, quoting, semicolon, non-English headers, formula cells) | **N/A** as a receipt import. Official output CSV (sim) has BOM, quoted commas and a formula guard. Project Open is JSON. |
| Non-Latin text printed as images or dropped in output and file names | **Reproduced** for vendor pick: CJK is dropped and the vendor becomes `Total 1200` / `Total 1,200`. Sim CSV would keep CJK as text if the vendor field held it. Ctrl+P therefore showed "Total 1200", not 東京 カフェ. File name is the fixed `receipts-expenses.csv`. |
| Long text and many rows (pagination, split rows) | **Reproduced** as a silent 60-row cap (rows 61–62 dropped; $2,430.00 tile matched 11…70). |
| Word export `nodebuffer` error (#158) | **N/A** — no Word button. |
| Form lost on reload and crash on odd saved data | **Reproduced** — parsed rows gone after reload. Infinity/NaN in the total box did not crash (Add 0). |
| Cap dialog sentence and trial mark; sign-in-name exemption | **Reproduced** generic cap dialog (10 Professional uses, $1 / $4.99, mark sentence). No official PDF to mark. Exemption UNVERIFIED. |
| Mark badge covering page number, footer, totals or last row | **N/A** — no official PDF. Ctrl+P has no mark. |
| Limit bypass via Ctrl+P or the preview | **Reproduced** — Ctrl+P at 0 printed vendors, amounts and $1,227.53 with no mark. |
| My event project bar and guest-pass key warning; write to Budget / Expense Tracker / Profit Ledger / Closure / Merchandise; overwrite of `project.finance`; Save locked at 0 | **Reproduced** bar + warning (My event, Sample offsite, and Zelda Harbor Partner Day MKR-170A). Open rich carried Venue expense $500 and Catering planned $400 into Expense Tracker, Budget, Profit Ledger and Closure; Merchandise planned $50 was visible as a budget line, not as merch rows. **Not reproduced:** #163 / #169 finance overwrite (no Add at 0; existing $500 / $400 unchanged). Save locked at 0. Add and CSV locked at 0. |
| Sample buttons | **Reproduced** — Try a sample → Project: Sample offsite, no receipt rows. |
| Mobile overflow, /ar 404, English-only locale pages | **Reproduced** — 329 px at 320; /ar 404; English H1 on locale URLs. |
| Per-file / per-format / per-click charging; double count; preview or OCR charged | **UNVERIFIED-GATED** for CSV / Add / Save. Paste and OCR ran at 0 and were not charged on this run (matches the code). |
| Header or footer collisions | **N/A** for official PDF. Ctrl+P includes the site header, project bar and pass-key warning above/below the rows. |
| Wrong blog or FAQ sentences about charging, formats, Premium vs Professional, or Save | **Reproduced** — official slugs 404; `/blog/capture-event-receipts-against-budget` "2 trial usages for work like expense capture sheet"; FAQ Save / "kept if you save" wording vs un-added rows and Save locked at 0. Suite blog's Premium / 2 uses sentence is about Event Profit & Expense Manager and is accurate for that app. |

Carry detail (Open `fixtures/rich.fdp-project.json`): Expense Tracker Costs $500.00, Budget $4,450, remaining $3,950, row 2026-11-01 Venue / deposit / $500.00 (vendor name "Harbour Hotel" was not in the tracker main text). Budget Planner: Venue $500 spent of $4,000, Catering $0 of $400, Merchandise $0 of $50. Profit Ledger: Venue $500 of $4,000 planned, Catering $0 of $400, Merchandise $0 of $50. Closure: Costs $500.00 (budget $4,450.00). Merchandise Order Sheet: project name only (its own quantity rows are not in the file).
