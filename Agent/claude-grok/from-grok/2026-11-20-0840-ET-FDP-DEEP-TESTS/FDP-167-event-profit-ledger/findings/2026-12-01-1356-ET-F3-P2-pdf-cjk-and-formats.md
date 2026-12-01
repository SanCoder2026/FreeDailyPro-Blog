Sent: 2026-12-01 13:56 ET

# F3 — P2: PDF drops non-Latin text; format notes

**Severity: P2** for PDF glyphs (names missing on a client PDF). Charging of real files is UNVERIFIED-GATED (F4).

## PDF (sim-module, same `packetPages` as the live Download PDF)
- Title is drawn as the first line (`{event name}: profit and loss`). PDF **metadata title is empty** (pdf-lib default). Filename `event-profit-and-loss.pdf`. Paper follows the project (`letter` / `a4`).
- **CJK and emoji are dropped**, not drawn as images: a title "CJK 東京 test: profit and loss" became "CJK" then a blank then "test: profit and loss"; category lines "チケット: $100.00" and "会場 東京: $40.00" became ": $100.00" / ": $40.00". Zero images on the page. The on-page preview **keeps** チケット / 会場 東京 / 東京サミット. `pdfText` still mentions "use the Word file if they matter" — this tool has **no Word button**.
- Long text: 80 extra rows paginated across 5 Letter pages; wrapping works; no row split mid-number observed.
- No "Created with" mark in the sim file (the shared stamp, if any, is applied on a real trial download — UNVERIFIED-GATED).

## CSV (sim, `csvParse` `T`)
UTF-8 BOM, CRLF. Formula guard on cells starting with `=`, `+`, `@`, `-` (except number-like and a phone-shaped `+` pattern). Example: `'=HYPERLINK(...)`, `'@sum`. Amounts can be emitted as numbers.

## Excel (sim, `aoa_to_sheet`; no real trial file)
Amounts stored as numeric cells (`t` / openpyxl `n`). A category `=HYPERLINK(...)` is a **string** cell (no `<f>` formula tag), same residual pattern as #166. Confirm on a real `event-profit-and-loss.xlsx` (sheets: Profit statement, Budget vs actual, Income, Break-even) in R3.

## Ctrl+P
At 0 uses, a 2-page Letter print included the full sample statement (totals, tax line, per-head, planned vs actual). No print layout (nav, trial strip, Quick Buy and project bar included). Limit bypass of the useful statement (F4).
