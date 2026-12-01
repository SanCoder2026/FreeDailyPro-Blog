Sent: 2026-12-01 12:31 ET

# F5 · P3 · Layout, text and file details · 2026-12-01 12:30 ET

- **Long title:** shrinks to 16 pt, then runs past the right edge (ends at x = 616 pt on a 612 pt page; the last letter of "Region" is lost).
- **Subtitle:** not wrapped; a long one runs to the page edge (x = 612 pt).
- **Non-Latin:** CJK, Arabic and Hindi are drawn as images (not selectable or searchable). Arabic word order is reversed. Japanese day headings are correct ("2026年12月1日火曜日").
- **Emoji note** says "…use the Word file if they matter"; this tool has no Word file.
- **PDF:** title empty (no metadata), untagged; file always `programme.pdf`. The site's own guide recommends names like "Programme_WorkshopDenver_2026-10-24_v2.pdf".
- **Text inputs:** `=HYPERLINK(...)` and `<script>` print as text (PDF only; no CSV, so formula injection is N/A).
- **Pagination:** 150 items → 13 pages, rows never split across pages, "n / N" page numbers in the footer; 40 items → 3 pages.
- **Dates:** the day heading is in the project locale (en-US "Tuesday, December 1, 2026"; de "Dienstag, 1. Dezember 2026"); 29 Feb 2028 is fine. The typed-mode "Day" uses the device's local date (11:57 ET → 2026-12-01), so the UTC-ahead-after-7 pm issue is not reproduced in code. A real after-7-pm check is not run.
