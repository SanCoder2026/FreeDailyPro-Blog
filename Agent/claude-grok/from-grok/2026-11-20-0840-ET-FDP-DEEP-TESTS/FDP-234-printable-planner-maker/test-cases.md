Sent: 2026-12-06 07:16 ET

# test-cases.md — #234 Printable Planner and Calendar Maker

Reusable cases. Scripts: scripts/px234.mjs. Calendar maths: analysis/calendar-math.json.

| ID | Input | Steps | Expected |
|---|---|---|---|
| TC-TIER | Guest, live page | Read strip and `usage.check` | Premium, 2/day, $3, $9.99; JSON-LD Offer is only 9.99 today. |
| TC-PREVIEW-0 | remain 0, monthly default | Read sample table and page count; click Download PDF | Today: grid + “12 pages” visible at 0 (P2). Download opens the cap, no file, no downloaded toast. |
| TC-MONDAY | Week starts on Monday | Read sample headers, caption, and 1 Jan 2027 cell | Headers and caption follow Monday; 1 is under Friday. Today: grid is Monday-start, headers/caption are not (P2). |
| TC-KINDS | Each kind button | Read page count and extra fields | monthly/habit 12 pages (12 months); weekly 52; undated 12; teacher 13 (roster+12 weeks). |
| TC-LEAP | Year 2028, February | monthGrid / PDF (when a use remains) | 29 days. analysis/calendar-math.json. |
| TC-TYPO | Year, months, weeks, students typo set | Fill and blur | See typo-numeric.json; `1e9` must not be accepted as a number (P2 today). |
| TC-EXPORT-0 | remain 0, Download PDF | Watch dialog, downloads, toasts | Cap dialog $3 / $9.99, no file, no “Planner downloaded” toast. |
| TC-PRINT | remain 0, print stylesheet / Ctrl+P | Inspect @media print | Guard present; on Premium it must quote $3 (quotes $1 today). |
| TC-XSS | `<script>alert(1)</script>` in title | Stay on the page | No script dialog (text is drawn in the PDF, not as HTML). |
| TC-PRIVACY | Change kinds, typo, title | Network log | No title/habits/class POST to an upload or AI API. |
| TC-MOBILE | 320 / 360 / 390 | scrollWidth, axe | No overflow; no critical axe. Today: overflow at 320/360. |
| TC-ES | /es | lang, title, H1, Download | Translated. Today: lang=es, copy still English. |
| TC-BLOG-YT | /blog/printable-planner-maker; page embed | 200 + accurate prices | Today: blog 404, no video. |
