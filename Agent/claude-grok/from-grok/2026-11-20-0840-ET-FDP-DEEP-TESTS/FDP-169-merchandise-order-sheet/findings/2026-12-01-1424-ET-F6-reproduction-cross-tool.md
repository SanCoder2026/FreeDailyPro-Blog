Sent: 2026-12-01 14:24 ET

# F6 — Cross-tool findings (reproduced / not reproduced / N/A)

| Item | Result |
|---|---|
| European and odd number misreads on every numeric box; wrong line / grand totals | **Reproduced (P1, F1).** People `49,99`→4999 ($57,114.50); `1e9`→2.15 billion units / $11.425 billion; `1,5`→15; `1,000`→1000; `$8`/`€8`→8. Quantity and unit cost: `49,99`→4999. `-3` people is clamped to 0; `-3` cost/qty became 3. |
| CSV import quirks | **N/A** — no import button. |
| Non-Latin text as images or dropped | **Reproduced as images in the sim PDF** (CJK and Arabic are drawn, readable, not in the text layer). Kept as text in sim CSV. Official file names are fixed (`merchandise-order.pdf` / `.csv`). |
| Long text / many rows | **Partial.** A third item worked; hundreds of rows not loaded; no pagination. |
| Word `nodebuffer` (#158) | **N/A** — no Word button. |
| Form lost on reload; crash on odd saved data | **Reproduced for merch rows** (reload restored defaults; CJK/formula names gone). Merch is not in the project file (F2). Odd Open of a normal project did not crash. |
| Cap dialog; trial mark; sign-in-name exemption | **Cap dialog reproduced** (Professional, 10 uses, $1 / $4.99, generic PDF/image mark sentence). Official trial files **UNVERIFIED-GATED**. Sign-in exemption N/A until a real PDF is captured. |
| Mark badge covering page number, footer, totals or last row | **UNVERIFIED-GATED** for official PDF. Sim PDF has an event-name footer, no badge, no page number. |
| Ctrl+P or preview bypass | **Reproduced (print).** No preview button. Ctrl+P at 0 printed the full order and totals. |
| "My event" bar and guest-pass key warning; carry into Budget #163, Expense Tracker, Profit Ledger #167, guest list #168; finance overwrite; Save cost / locked at 0 | **Reproduced.** Pass-key warning present. Empty People uses guest heads (3) correctly. Add to budget overwrote Merchandise planned $50→$282 and showed in Budget ($4,282 planned) and Profit Ledger ($282 planned, heads 3). Venue expense $500 unchanged — #163 finance overwrite of expense amounts **not reproduced**. Guest list still showed People coming 3. Save **locked at 0**. Whether Save costs a use, and that it would not store merch rows, is in F2 / RERUN. |
| Sample buttons | **Reproduced.** "Try a sample" → Sample offsite, "Empty uses confirmed and attended guests with plus-ones (5)", 6 shirts $48.00 + 100 totes $250.00, surplus $235.00. |
| Mobile overflow, /ar 404, English-only locale pages | **Reproduced (F5).** |
| Per-file / per-format / per-click charging, double count, preview charged | **UNVERIFIED-GATED** with uses. At 0, Copy, PDF, CSV and Save are locked. Add to budget runs and is uncharged at 0. |
| Header or footer collisions | **Sim PDF:** clean one-page layout, event name in the footer. **Ctrl+P:** site chrome and a split between the items (page 1) and the tiles (page 2). |
| Wrong blog / FAQ sentences (Premium / 2 uses / Copy uncharged; 404 slugs) | **Reproduced** on `/blog/run-prize-draw-and-event-merch` (Merchandise Order Sheet called a Premium Application, 2 trial uses). Official tool slugs 404 (same family as #168). On-page FAQ and cap dialog do not repeat that claim. FAQ save/persist wording is F2. |
