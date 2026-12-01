Sent: 2026-12-01 17:47 ET

# F6 — Cross-tool findings (reproduced / not / N-A)

| Finding | Result |
|---|---|
| European / odd number misreads in money and count boxes | **Reproduced** on quotes (form `4.200`→$4.20; import `1e9`→19, `10-20`→1020) and on PO tax (`4.200`→4.2%, `1e9`→$7,600,000,760, 500% accepted). Budget planned typo cited from same-hash #163 / #178 (`1e9`→19). `49,99` / `1.234,56` / `1,5` / `7.5` parse correctly on import. `€` amount with a currency column stored as EUR, not forced to USD. Zero allowed; negatives rejected on the quote form, silent 0 on PO tax. No Infinity/NaN. |
| #174 CSV import wrong winner | **Reproduced** (same JS; Alpha $4.20 / Theta $0 / Beta $19 live here). |
| #163 / #167 typo P1 | **Reproduced by same hash** (`budgetOps-CUSjXK0_.js`). |
| Date / time misreads; #174 UTC expiry; UTC today after 19:00 ET | **Reproduced in code** (`L()` = `toISOString().slice(0,10)`). Live after 19:00 ET is R7. Default PO/slip date is local, not UTC. |
| CSV / import quirks (BOM, quoting, semicolons, Nom, formula cells) | **Partial.** BOM file imported; semicolon file imported; French `Nom`/`Montant` headers rejected ("missing … Vendor, Amount"); formula vendor stored raw; official escape UNVERIFIED-GATED (R1). |
| CSV formula injection unescaped | **UNVERIFIED-GATED** on the official CSV; stored raw in the project. #174 official CSV escaped; Copy was raw. |
| Non-Latin vendor names dropped or drawn as images | **Not reproduced** in the project or on-page list (東京屋, مورد kept). Official PDF UNVERIFIED-GATED. |
| Long lists (dozens of vendors, hundreds of lines) | **N/A this run** (13 imported rows plus sample; no hang observed). |
| Word export `nodebuffer` (#158) | **N/A** (no Word). |
| Form lost on reload / crash on odd saved data | **Not reproduced** for the sample (reload kept Sample offsite, Greenleaf, ClearView). Odd saved data not force-fed. |
| Cap dialog sentence and trial mark; Premium prices $3 / $9.99 | **Reproduced.** "You've used today's trial uses" plus $9.99 / $3 and the mark-removal sentence. Official mark on a real PDF UNVERIFIED-GATED. |
| Limit bypass via Ctrl+P or preview | **Reproduced.** Ctrl+P 2 Letter pages, no mark. No on-page preview of the PO or slip. |
| My event project bar and guest-pass key warning; carry; Save at 0; write buttons | **Reproduced.** Warning present (shared Event file includes guests). Carry: quotes on #174 and #146; budget on #163 and #178; #337 packing slip does not read the project. Save locked at 0. Add to budget, Add to ledger, import and Start from quote uncharged. |
| Sample button | **Reproduced, uncharged.** Catering quotes already expired (F2). |
| Mobile overflow, /ar 404, English-only locale pages | **Reproduced** (F5). |
| Per-file / per-format / per-click charging; double count; preview charged | **UNVERIFIED-GATED.** Blank budget CSV uncharged at 0; other exports locked. |
| Header or footer collisions | **N/A** on official files (gated). Ctrl+P includes site chrome. |
| Wrong blog / FAQ sentences; 404 official slugs | **Partial.** Pack guide Premium wording is right; sample catering section is stale. #174 guide still says 2 uses. Official slugs 200; unofficial aliases 404. FAQ "enter once" over-claims (F2). |

#146 tax / JPY % findings are **reproduced in family** on this shared trade-document engine for USD typo cases; JPY was not retyped here.
