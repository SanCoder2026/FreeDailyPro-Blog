Sent: 2026-12-01 17:06 ET

# F6 — Cross-tool reproduction (#163–#177)

| Finding | This URL |
|---|---|
| European / odd number misreads | **Reproduced:** Profit Heads `1e9`→$0.00 per head, `4.2` as 4 heads (same JS as #167). Budget planned `1e9`→19, `4.200`→4.2 (same JS as #163). Zero/empty denominators hide per-head and break-even (no Infinity/NaN). Comma cases cited from #167, not retyped. Receipt paste/OCR typo (#170) not re-walked on this URL. |
| Date / UTC “today” after 7 pm ET | **Reproduced in spirit (timesheets):** First date defaulted to **December 1, 2026** (local today at 17:02 ET), not Nov 13–14. Expense dates in the official Excel are calendar `2026-10-01` / `2026-10-05` (text). |
| CSV / import quirks | **Partly:** official Excel uses values (no `<f>` formulas). Blank template is a header row, uncharged at 0. Official budget/profit CSV and formula-injection on those files UNVERIFIED. `Nom` / receipt import not re-run here (same #163 / #170 modules). |
| Non-Latin names | **N/A on official files** (Harbour Hotel, ClearView AV). #167 CJK drop in a sim profit PDF remains a same-JS residual, not re-exported here. |
| Long lists | **Not retested** on this URL. |
| Word `nodebuffer` | **N/A** (no Word button on the steps checked). |
| Form lost on reload / crash | **Not reproduced** for the sample: Sample offsite and $2,121.70 survived reload. No crash on typo. |
| Cap dialog and mark | **Reproduced (Premium):** “Today's trial uses are done”, 2 uses, $9.99 / $3. Official profit PDF has the pill; Ctrl+P does not. |
| Ctrl+P / preview bypass | **Reproduced:** 3-page budget print has no mark and includes chrome. |
| My event bar, pass-key, carry, Save | **Reproduced.** Bar and pass-key warning present. Sample offsite carried to #163, #167, #170, #151, #169, #144, #176, #165 and #174. Professional siblings still showed 10 remaining. Save locked at 0. |
| Sample buttons | **Reproduced**, uncharged. |
| Mobile overflow, `/ar`, English locales | **Reproduced:** 320→329, 360→377; `/ar` 404; other locales 200, English H1. |
| Per-file charging | **Partly verified:** one use per official profit PDF and budget Excel; no double count; sample, Copy (unknown) and Blank CSV uncharged. Other formats UNVERIFIED. |
| Header/footer collisions | **Not seen** on the short official profit PDF. |
| Blog / FAQ charging sentences and 404 slugs | **Partly:** official pack guide correctly says Premium, 2 uses, each export one use. The related Profit Ledger blog still mislabels #167 as Premium with 2 uses (#167 reproduced). Several name-like slugs 404. |
