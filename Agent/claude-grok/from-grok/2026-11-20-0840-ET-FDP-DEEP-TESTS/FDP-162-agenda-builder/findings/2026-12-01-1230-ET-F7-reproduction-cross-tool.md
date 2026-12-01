Sent: 2026-12-01 12:31 ET

# F7 · Cross-tool findings: reproduced or not · 2026-12-01 12:30 ET

| cross-tool finding | #162 result | evidence |
|---|---|---|
| EU / odd number and time formats | **Partly reproduced (P3, F4)** | "9.30" read right; "9h30", "noon", "1,5 h", "90 min" skipped with a visible alert (no durations exist) |
| 12h vs 24h, midnight rollover | **Reproduced (P1, F1)** | 1:30 → 01:30 moved to the top; "1:30 pm-2" → 01:30 "pm-2 …"; 00:30 after 23:00 printed first; 23:00–01:00 flagged as an error |
| Negative / odd values | Not reproduced | "-9:00", "9:60", "24:00" refused and listed |
| Date misreads | Not reproduced | day from the date box / project; heading built at 12:00 UTC from the ISO day; locale formats right; local "today" (not UTC) |
| Non-Latin as images / file names | **Reproduced (P3, F5)** | images in the PDF; Arabic order reversed; file name is always `programme.pdf` |
| Long text and many items | **Partly reproduced (P3, F5)** | long title/subtitle off the edge; 150 items paginate cleanly, rows not split |
| Word export failing (nodebuffer) | N/A | no Word button; the emoji note wrongly mentions a Word file |
| Form lost on reload | **Reproduced for typed mode (P3, F4)** | project-sourced sessions kept in the tab |
| Crash on odd saved data | Not reproduced | bad entries dropped; wrong files refused |
| Cap dialog sentence | **Reproduced** | "Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images." |
| Trial output carries a mark | **Reproduced (real)** | “Created with FreeDailyPro.com” badge on all 6 real PDFs, bottom right (x 472–590, y 762–773 text) |
| Mark-exemption words | No | none in `agenda-builder` |
| Mark badge over page number / footer / last rows | **Reproduced (real, P2, F3)** | on the 3-page real programme the badge covers "ext 12" and the page number "1 / 3" on every page; the short footer stays clear; last rows clear |
| Limit bypass via Ctrl+P / preview | **Partly reproduced (P2, F3)** | unmarked 480 px page-1 preview prints and saves |
| 'My event' project bar and pass-key warning | **Works as intended** | shown with "Project: My event. Kept in this tab only, then erased." and the pass-key note; the sample "Sample offsite" (6 sessions, 2 days) carries into Event Day Schedule, Run-of-Show Cue Sheet, Program & Show-Day Planner, Guest List Tracker and Checklist Planner in the same tab |
| Save project at 0 | **Locked (P2, F3)** | cap dialog; no file |
| Sample button | Works | "Try a sample" loads "Sample offsite" with 6 sessions; preview updates |
| Mobile overflow | **Reproduced (P3, F6)** | 329 / 377 px |
| /ar 404; English locales | **Reproduced (P3, F6)** | |
| Per-file or per-format charging | **Reproduced (real, P2)** | one use per click, whatever the file; Save project also costs one |
| Double count | **Reproduced (real, P2)** | the identical programme downloaded twice cost 2 uses |
| Test page or preview charged | Not reproduced | the preview takes no use |
| Header/footer collisions | Not reproduced inside the PDF | the footer and page number share one centred line; the badge collision is F3 |
| .ics | N/A | none here (Calendar Invite Maker is separate) |
| Formula injection | N/A | no CSV; `=HYPERLINK` prints as text |
| Privacy | Not reproduced (good) | 0 marker hits in 1,447 requests; nothing sent; project in sessionStorage only |
