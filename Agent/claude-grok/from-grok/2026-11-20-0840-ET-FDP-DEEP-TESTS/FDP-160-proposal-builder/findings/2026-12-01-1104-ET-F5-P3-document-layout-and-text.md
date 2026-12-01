Sent: 2026-12-01 11:05 ET

# F5 · P3 · Document layout and text · 2026-12-01 11:04 ET

- **Long client name:** the centred subtitle "for <client>" runs off both page edges in the PDF (sim long-text, p1); a 375-character link runs past the right edge (x = 615 of 612 pt).
- **Non-Latin text** (Japanese, Arabic, Hindi) is drawn as images in the PDF (not selectable/searchable); emoji are dropped with an on-page note ("Emoji … may not show in the PDF … use the Word file"). Word keeps the text.
- **File names** drop accents and non-Latin letters: `proposal-zelda-harbor-gmbh.docx`; a Japanese-only client gives `proposal-client.docx`; long names give 80+ character file names.
- **Valid for (days):** the box strips everything except digits and dots, so "-1e5,5 days" becomes **155** and "1.5.5" prints "valid for 1.5.5 days"; no range check.
- **Date:** an impossible date typed into the builder (2026-02-30) prints as is (sim); the page's date box refuses it.
- **No page numbers or footer**; Word author is "Un-named"; PDF title metadata empty.
- `=HYPERLINK(...)` and `<script>` print as plain text (no spreadsheet export).
