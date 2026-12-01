Sent: 2026-12-01 12:55 ET

# F8 · Cross-tool findings: reproduced or not · 2026-12-01 12:54 ET

| cross-tool finding | #163 result | evidence |
|---|---|---|
| EU numbers, odd/negative values, other currency symbols | **Reproduced (P1, F1)** | `4.200`→4.2, `25.000`→25, `€1.500`→1.5, `1e9`→19, `10-20`→1,020, `$1.2M`→1.2, `-500`→0 silently; import keeps -300; totals and files wrong. `49,99` read right |
| Date misreads | N/A | no date box; every expense is stamped with today's local date (a gap, F4) |
| Non-Latin text | Not reproduced | Excel/CSV are UTF-8 text with a BOM ("東京 会場" kept, sim); fixed file names `event-budget.xlsx` / `.csv` |
| Long text and many lines | Not reproduced | 150 lines and 300 expenses summed exactly (sim); page lists the latest 20 expenses with a note; no PDF to paginate |
| Word export failing (nodebuffer) | N/A | no Word button; Excel is SheetJS `write(type:'array')` and opens cleanly (openpyxl) |
| Form lost on reload | Not reproduced | budget kept in the tab's project on reload; a new tab starts empty (as the bar says) |
| Crash on odd saved data | Not reproduced | no crash; negatives accepted (F3) |
| Cap dialog sentence | **Reproduced** | "…Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images." |
| Trial output carries a mark | No (N/A for files) | Excel/CSV not stamped; no exemption word needed (`event-budget-planner` has none) |
| Badge over page number, footer or totals | N/A | no PDF or image output |
| Limit bypass via Ctrl+P / preview | **Reproduced (P2, F5)** | whole budget prints at 0 uses (4 pages, no print layout) |
| 'My event' bar and pass-key warning | Works | shown; project carries to Event Profit & Expense Manager and Event Profit Ledger (the budget's expenses and categories appear there; Closure Report Maker shows the $1,234.56 expense) |
| Save project costs a use / locked at 0 | **Reproduced (P2, F5)** | 1 use with uses (7 → 6); cap dialog at 0 |
| Sample button | Works | "Sample offsite": $4,600 planned / $2,121.70 spent / $2,478.30 left = independent |
| Mobile overflow | **Reproduced (P3)** | 329 / 377 px |
| /ar 404; English locales | **Reproduced (P3)** | |
| Per-click charging (#162) | **Not reproduced (good)** | the same Excel and the same CSV again were not charged |
| Per-format charging | Reproduced (by design) | Excel 1 use, CSV 1 use for the same budget |
| Double count | Not reproduced | one `usage.log` per charged file |
| Preview charged | N/A | no preview |
| Header/footer collisions | N/A | no PDF |
| Formula injection | Not reproduced (good) | CSV prefixes `'` on `= + - @` text; Excel stores text cells |
| Privacy | Not reproduced (good) | 0 marker hits in 1,535 requests to 12 hosts; budget only in sessionStorage |
