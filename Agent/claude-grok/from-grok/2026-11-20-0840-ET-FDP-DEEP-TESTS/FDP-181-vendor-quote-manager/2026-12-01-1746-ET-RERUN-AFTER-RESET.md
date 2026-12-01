Sent: 2026-12-01 17:47 ET

# Rerun rows — FDP-181 Event Vendor Quote Manager

Needed when a guest with Premium uses appears, or after 19:00 ET for the UTC date check. Do not spend Save until a real file is captured. Stop at email / Stripe / sign-in.

| ID | Why | What to capture |
|---|---|---|
| R1 | Official comparison CSV | `quote-comparison.csv` first download and re-download; UTF-8 BOM; formula vendor escaped with a leading `'`; CJK/Arabic as text; cheapest / expired columns; pool drop |
| R2 | Official budget files | Excel and budget+expenses CSV; values vs formulas; BOM; whether Blank CSV stays uncharged when uses remain |
| R3 | Official PO PDF | Generate after Start from accepted quote + 8.25% tax; `/Title`; "Created with FreeDailyPro.com" pill; $822.70 fidelity vs the on-page total; typo tax 500% / `1e9` if reprinted |
| R4 | Official packing-slip PDF | Generate after a described line; no prices; quantities; CJK/Arabic names; title and mark |
| R5 | Copy and CSV template with uses | Whether Copy drops the pool when remaining is known; whether the quote CSV template costs a use (it is locked at 0 here; #174 previously metered the template) |
| R6 | Save project with uses | Confirm Save costs a use; already locked at 0 on this pack |
| R7 | UTC expiry after 19:00 ET | Live check that `L()` is the UTC date so a valid-until of "today" ET can show Expired after 19:00 ET (same JS as #174; code-confirmed, not live after 19:00 on this run) |
| R8 | Quick Buy email prompt | This run did not isolate a distinct email form; stop at the prompt, no card |
| R9 | Sign-in mark exemption | Whether a signed-in plan removes the mark (N/A here) |
| R10 | Per-file / per-click / double count | First vs repeat Generate on PO and packing slip; whether preview (none on these forms) would be charged |
