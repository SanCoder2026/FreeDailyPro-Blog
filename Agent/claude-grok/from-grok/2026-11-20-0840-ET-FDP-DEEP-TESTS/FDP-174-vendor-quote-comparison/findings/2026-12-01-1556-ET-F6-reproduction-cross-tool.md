Sent: 2026-12-01 15:57 ET

# F6 — Cross-tool findings (reproduced / not reproduced / N/A)

| Finding | This tool | Verdict |
|---|---|---|
| European / odd number typo in amount, qty, tax, deposit, score; currency symbols as dollars; #167/#169/#170 P1; wrong totals / winner | Form parser handles `49,99` / `1,5` / mixed grouping correctly; `4.200` → $4.20; `€`/`£` stored as USD; import digit-strips `1e9`→19 and `10-20`→1020 and can mark $4.20 cheapest | **Reproduced (P1)** for `4.200`, foreign symbols, and import digit-strip. `49,99` as 4999 **not** reproduced on the form |
| Bare time/date misreads; MM/DD vs DD/MM; UTC today after 19:00 ET | Valid-until is `type=date`. Import requires year-month-day. Expiry uses UTC `toISOString` date; a "valid until today" quote expires at 19:00 ET | UTC-today **reproduced** (P2). MM/DD swap **not reproduced** (rejected) |
| CSV import quirks (BOM, quoting, semicolons, Nom, formula cells, duplicates) | BOM rich CSV imported. Formula row skipped (quoting broke columns). Semicolon + Fournisseur/Prix rejected. `4.200` / `1e9` / `10-20` misread (F1) | **Reproduced** for Nom/semicolon and formula-row skip; typo values are P1 |
| Non-Latin names as images or dropped | CJK and Arabic as text in CSV, Copy, Ctrl+P and the on-page list. No official PDF | **Not reproduced** (kept as text). Official PDF image-layer **N/A** |
| Long lists | 60 quotes / 8 groups opened without a freeze | **Not reproduced** (no freeze on this size) |
| Word `nodebuffer` (#158) | No Word button | **N/A** |
| Form lost on reload / crash on odd saved data | Reload keeps accept + budget line. Formula name, CJK, Arabic, expired and rejected rows did not crash | **Not reproduced** |
| Cap dialog; trial mark; #171 pill; #172 page-number coverage; sign-in exemption | No official PDF. Ctrl+P unmarked. Cap not reached | Mark-on-PDF **N/A**. Cap **UNVERIFIED** (R1) |
| Limit bypass via Ctrl+P or preview | Ctrl+P prints the form with amounts and names, no mark, no use spent | **Reproduced** (P2) |
| Project bar and pass-key warning; Add to budget write; Save cost; write buttons charged | Bar and warning present. Add to budget writes planned 3800 + note, uncharged, refuses a duplicate line. Carries to Budget, Ledger, Closure, Manager. Save costs 1 use | Write-back **reproduced**. Save charge **reproduced** (unlike #173). Locked at 0 **UNVERIFIED** (R3) |
| Sample buttons | Try a sample uncharged; catering quotes already expired on 1 Dec 2026 | **Reproduced** (uncharged; stale dates) |
| Mobile overflow, /ar 404, English-only locale pages | /ar 404; English H1; some locale desktops overflow | **Reproduced** |
| Per-file / per-click charging; re-download; Copy; Save 1 or 0 | Template 1, first CSV 1 (official), re-CSV 0, Copy 1 if `known` else 0, Save 1. No double count on official first CSV | Re-download **not** #162. Copy **conditional** (#173). Save **1** (#171/#172, not #173) |
| Header or footer collisions | No official PDF | **N/A** |
| Wrong blog/FAQ (Premium vs Professional, 2 uses, Copy not metered, contents) | Official slug says **"2 trial usages"** for the CSV download. No "Copy not metered" line. FAQ sibling pointer is Vendor Quote Manager (correct) | **2 uses reproduced** (P2). #173-style wrong sibling **not reproduced** |
