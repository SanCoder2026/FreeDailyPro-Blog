Sent: 2026-12-01 13:10 ET

# F6 · Cross-tool findings: reproduced or not · 2026-12-01 13:08 ET

| cross-tool finding | #164 result | evidence |
|---|---|---|
| EU / odd numbers | **Reproduced in Move dates (P1, F1)** | `4.200`→4,200 days, `7.5`→75, `1e9`→19, `1,5`→15 |
| Date misreads (MM/DD vs DD/MM, impossible dates) | **Not reproduced** (refused, not misread) | CSV import warnings; date picker on the page; 29 Feb 2027 / 31 Apr refused |
| UTC "today" after 7 pm ET | **Not reproduced** | "today" and the default event date use the local calendar (NY 2027-03-01; Tokyo, already 2 Dec, 2027-03-02) |
| Weeks-before / DST / leap / past event | **Not reproduced** (maths exact) | independent check and real page, including 2028-02-29 and a past Fundraiser |
| Non-Latin text | Not reproduced | Excel/CSV are UTF-8 with a BOM (東京 kept in sim); fixed file names `event-checklist.xlsx` / `.csv` |
| Long text and many items | Not reproduced | 43 tasks on the page; no PDF to paginate |
| Word export failing (nodebuffer) | N/A | no Word button; Excel is SheetJS `write(type:'array')` and opens (openpyxl) |
| Form lost on reload | **Partly**: tasks and tick-offs kept; the Event date box resets (F4) | |
| Crash on odd saved data | Not reproduced | no crash (F4) |
| Cap dialog sentence | **Reproduced** | mark-from-PDFs-and-images sentence, including for Copy and CSV |
| Trial output carries a mark | No (N/A for files) | Excel/CSV not stamped; `event-checklist-planner` has no exemption word, and none is needed |
| Badge over page number / footer / last rows | N/A | no PDF or image output |
| Limit bypass via Ctrl+P / preview | **Reproduced (P2, F3)** | whole checklist prints at 0 (3 pages, no print layout) |
| 'My event' bar and pass-key warning | Works | shown; the sample "Sample offsite" carries the bar into Program & Show-Day Planner, Event Day Schedule, Event Budget Planner and Agenda Builder in the same tab |
| Save project costs a use / locked at 0 | **Locked at 0 (P2, F3)** | cap dialog; whether it costs a use when uses remain needs a rerun (R8) |
| Sample button | Works | three sample tasks, 33% done, two overdue — matches the project sample and the independent figures |
| Mobile overflow | **Reproduced (P3)** | 329 / 377 px |
| /ar 404; English locales | **Reproduced (P3)** | |
| Per-click vs same-file charging (#162 / #163) | **Mixed; rerun** | Copy charged (10→9). Excel right after Copy, and the same Excel again, did not charge. The shared pool then jumped to 10 uses used, so CSV / Blank / Save with uses are not cleanly measured (R2–R8) |
| Double count | Not seen on a single click | one `usage.log` on Copy |
| Preview charged | N/A | no preview |
| Header/footer collisions | N/A | no PDF |
| Formula injection | Not reproduced (good) | CSV prefixes `'` on `= + - @` text (sim); Excel stores titles as text |
| Wrong blog / FAQ sentences about charging or contents | **Partly (F4, F5)** | FAQ "rows skipped" vs kept; blog does not mention Blank CSV and Save project being locked at 0 |
| Privacy | Not reproduced (good) | 0 marker hits in 1,519 requests to 12 hosts; tasks only in sessionStorage |
