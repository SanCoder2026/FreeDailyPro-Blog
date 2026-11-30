Sent: 2026-11-30 10:14 ET

# F5 (P2, live) CSV report: formula injection from shape names

Generated 2026-11-30 10:14 ET.

K01-csv-injection.pptx has two pictures named `=HYPERLINK("https://example.com/x","click")` and `+cmd|calc!A1`. The CSV's Shape column holds them as raw values (`"=HYPERLINK(""https://example.com/x"",""click"")"`, `"+cmd|calc!A1"`). Excel and Sheets treat a cell starting with = + - @ as a formula. Decks often come from other people.

**Fix:** prefix `'` to any cell starting with = + - @ or tab (OWASP CSV injection).
