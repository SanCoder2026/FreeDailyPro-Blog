Sent: 2026-12-01 15:01 ET

# F2 — P2: completeness and CSV import

The page does the core job: guests, hotel, room type, check-in/out, shares, room and room-night counts, peak night, overlap/roommate warnings, a plain-text block request, CSV and PDF. FAQ already says it does not book rooms or carry rates.

Gaps vs a typical hotel rooming template: cutoff date, confirmation number, bed type, payer / master bill, VIP, accessibility, official Excel/Word, group code. Notes can be imported (VIP late arrival, wheelchair) but the row UI does not show them. Dates are whole days only (disclosed).

Import:

- Rich UTF-8 BOM file (Maya/Lukas share, CJK, Arabic مريم حسن, José García, formula name, early arrival, leap): "8 rooms imported." Tiles **7 rooms, 16 room nights, peak 5** — the share pair is one room. Independent sum matches.
- Semicolon + `Nom` header: "The file is missing the required column: Guest." Aliases include Name / Occupant, not Nom or Nombre.
- Odd dates: "1 rooms imported, 5 rows skipped." Only the ISO row (`2026-10-16` to `2026-10-19`, 3 nights) was kept. `01/02/2026`, `10/16/26`, `5:30`, same-day and reversed dates were skipped with "must be a date written year-month-day." Safer than a silent MM/DD swap.
- 120 rows: imported in ~21 s, tiles **120 / 280 / peak 120**, nights 16–17 all 120 and 18 only 40, matching independent maths. No crash.

Suggested direction: accept Nom / Nombre (or document the required header). Show Notes on the row. Do not use the word "free" in new copy.
