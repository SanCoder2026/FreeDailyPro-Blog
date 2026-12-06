Sent: 2026-12-06 02:11 ET

# test-cases — FDP-203 EPUB Maker

Reusable cases for Claude. Inputs live under `corpus/`. Scripts: `scripts/px203-probe.js`, `px203-main.js`, `px203-follow.js`, `px203-follow2.js` (Playwright, `NODE_PATH=/workspace/deep/tools-env/node_modules`, `serviceWorkers: 'block'`).

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | Official 3 chapters + cover, ISBN 978-0-306-40615-7 | Build; EPUBCheck 5.4.0; word-diff tokens | Valid EPUB 3, tokens present, nav/toc, cover-image, identifier `urn:isbn:9780306406157` |
| T02 | Year typo set 4.200, 1e9, 10-20, 49,99, -1, 7.5, 2028, 2024-2026 | Fill year, no Build | Build disabled; “Copyright year must be a four-digit year” (2028 uses the same message because it is above current+1) |
| T03 | ISBN typo set + 978-0-306-40615-8 | Fill ISBN | Build disabled; check-digit error. Empty ISBN allowed (UUID identifier) |
| T04 | ISBN 979-8-886-45172-6 | Build | `urn:isbn:9798886451726` |
| T05 | ISBN 0-306-40615-2 | Build | Accepted; identifier `urn:isbn:0306406152` (not auto-converted to 13) |
| T06 | ISBN 5012345678900 | Build | Today: accepted and printed as ISBN (F1). Expected after fix: blocked |
| T07 | Title `The River Clock </title><script>alert(1)</script>` | Build; unzip | Escaped entities in OPF and XHTML; no raw `<script>`; EPUBCheck clean |
| T08 | File name with spaces `Chapter 3 Night Watch.md` | Add; Build | Chapter title “Night Watch”; token `GAMMA_TOKEN_203_CH3_WATCH` |
| T09 | `unicode-scripts.md` + `short-unicode.md`, authors with 陳偉 مرحبا café | Build | CJK, Hangul, Arabic, Hebrew, Cyrillic, Greek, emoji present in XHTML |
| T10 | Language `ar`, title نصوص | Build | `xml:lang="ar"` set. Today: no `dir="rtl"` (F5/F7) |
| T11 | `styled-chapter.docx` | Build; unzip | Table intact; bold/italic; image embedded; empty alt; no `conformsTo`; FAQ currently disagrees (F6) |
| T12 | `load-80k.md` (~80,017 words) | Add; Build; word-diff | Import and build succeed; word count matches source; EPUBCheck clean |
| T13 | Remain 2, same inputs, two Builds | Record usageToday and usage.log | Today: 2→1 then 1→0 (F2). Expected after fix: 2→1 then 1→1 |
| T14 | Remain 0, valid book, click Build | Watch cap and download | Cap with $3/$9.99; no file |
| T15 | Remain 0, Ctrl+P | Stub window.print | Today: no cap, printCalls 0 (F4) |
| T16 | Open from Google Drive | Click | Stops at Google sign-in; do not continue |
| T17 | Drop official EPUB on /tool/epub-checker | Read headline | “No failures, with warnings to review” (cover), not “No problems found.” Not an EPUBCheck failure |
| T18 | Privacy capture during Build | Record POSTs | No manuscript tokens; usage.log has toolId + deviceId only |
| T19 | Locales es, de, fr, pt, zh, hi, ja, ko, id, ar | GET | ar 404; others 200 with English H1 (F5) |
| T20 | Mobile 320 / 360 / 390 | Screenshot, overflow count | Overflow count 0 in this run |
