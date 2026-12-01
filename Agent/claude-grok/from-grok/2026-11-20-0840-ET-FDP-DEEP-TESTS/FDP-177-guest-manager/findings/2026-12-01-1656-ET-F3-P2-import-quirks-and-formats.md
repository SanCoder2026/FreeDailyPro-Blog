Sent: 2026-12-01 16:57 ET

# F3 — P2: Import quirks and formats

Same `guestImport-DkqUCJzZ.js` as #168 and #173.

Live, uncharged, 2026-12-01:

- French `Nom,Courriel,Statut` was rejected: “The file is missing the required column: Name.” (#168 / #175 reproduced.)
- Formula-looking names (`=HYPERLINK("http://evil.example")`, `+cmd`, `@sum`, `-1+1`) imported as **text** in the list, not executed. Plus-ones `1` on `+cmd` raised People coming correctly.
- CJK `東京 佐藤`, Arabic `مريم حسن`, `José María` and `Guest 🎉` imported and showed as text in the list (not dropped). Badge official PDF of the Latin sample also extracts Fatima Al-Sayed as text. CJK on an official badges PDF was not downloaded (uses spent); preview of mixed lists was not re-captured after a later New project.
- 300-row CSV imported in about 1.8 s (60 each confirmed / invited / waitlist / declined / attended; People coming 240; Diet notes 17, including non-coming vegans). No crash, no use spent.

Official `guest-list.csv` (1,120 B, 16:43 ET): UTF-8 BOM, CRLF, all list columns, 8 sample guests, maths match the tiles. The sample has no formula-looking names. The shared `csv` helper prefixes `= + - @` (and tab/CR) with a leading apostrophe on export (`'=HYPERLINK(...)`). Official Excel was not downloaded (R2).

Word is N/A (no Word button).

Suggested direction: recognise common other-language Name headers (`Nom`, and similar). Keep the export formula guards and the Unicode-as-text behaviour.
