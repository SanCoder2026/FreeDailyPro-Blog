Sent: 2026-12-01 10:02 ET

# F7 · Cross-tool findings: reproduced or not · 2026-12-01 10:01 ET

| cross-tool finding | #159 result | evidence |
|---|---|---|
| EU number / MM-DD vs DD-MM date misreads | Not reproduced | no number fields; the date is a date picker printed as ISO yyyy-mm-dd |
| Unvalidated / impossible dates | **Reproduced (P3, F4)** | 2099-12-31, 0001-01-01, 22026-03-11 print without warning; impossible dates (2026-02-30) are refused by the date box |
| Non-Latin text as images or dropped (output) | Not reproduced | printed as selectable text by the browser (Hindi needs a system font) |
| Non-Latin in file names | N/A | the browser names the file from the page title, never from input |
| Long text | **Reproduced (P3, F4)** | long link cut at the page margin; 2,764 px page at 360 |
| Word export failing / nodebuffer | N/A | no Word button; the tool does not use docKit |
| Form lost on reload | **Reproduced (P3, F3)** | empty after reload; nothing saved |
| Crash on odd saved data | N/A | nothing is saved or restored |
| Cap dialog sentence | **Reproduced** | "…removes the “Created with FreeDailyPro.com” mark from your PDFs and images." — this tool's sheet is never marked (Q2) |
| Trial output carries a mark | No | browser print; no stamping step |
| Mark-exemption words | N/A | no stamping, so no exemption applies (the name has none of: sign, compress, protect, redact, bates, exhibit…) |
| Mark badge over page number/footer | N/A | no mark |
| Mobile overflow | **Reproduced (P3, F5)** | 329 / 377 px |
| /ar 404; English locales | **Reproduced (P3, F5)** | |
| Per-file or per-format charging | Not reproduced (code) | one output format; `tryUse` charges once per page load; RERUN R1–R3 |
| Double count | Not reproduced (code) | one log per page load predicted; RERUN R1 |
| Test page or preview charged | Not reproduced | typing and the live preview take no use |
| Save / Back up locked at 0 | N/A | no save or backup exists (F3) |
| 'My event' bar and pass-key warning | N/A | not on this page |
| Header/footer collisions | Not reproduced | no site header/footer on the sheet; Chrome's optional header/footer prints clear of the content |
