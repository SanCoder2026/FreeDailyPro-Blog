Sent: 2026-12-01 16:15 ET

# F2 — P2: completeness and CSV import

## What the product does

Four steps on one Event project: guests (needs a stay, arrival, departure, plus-ones, diet, access), rooming list (hotel, room type, check-in/out, shared with, computed nights / room-nights / peak / by type), a plain-text hotel block request, an arrivals/departures board with a pickup window (15–120 minutes, default 30), and Avery-style room labels filled from non-declined guests.

Independent maths on the official sample matched the tiles, the Copy block request and both official PDFs: 3 rooms, 5 room nights, 4 guests; 12 November 3 rooms / 4 guests; 13 November 2 rooms / 3 guests; Amara 1 night; Fatima and Lukas share one twin for 2 nights; Maya 2 nights. Check-out is the morning of departure. Leap (imported) 2028-02-28 to 2028-03-01 is 2 nights. Year-end 2026-12-30 to 2027-01-02 is 3 nights. Same-day and reversed dates are rejected on Add ("Check out must be after check in").

Sharing: a one-way "shared with" counts as one room when dates and hotel match (same rule as #171).

## Gaps vs a typical hotel block / rooming manager

No cutoff date field, confirmation number, bed type as a first-class field, payer / master bill, VIP, group / block code, group rate, attrition clause, pickup vs cutoff, tax, official Excel or Word on the rooming step, per-hotel sheets, arrivals day-sheet as a separate hotel fax form, shuttle times as their own object, or `.ics`. Dates are whole days (the arrivals step adds `type=time` and flight number). Notes can be imported and are in the rooming CSV shape, but the row UI does not show them. The FAQ tells the planner to *ask the hotel* for a cut-off date — that is honest, but the block request itself has no cutoff line.

There are no occupancy-vs-capacity or cost-per-night calculators. Currency boxes are not present. Attrition / shortfall / comp rooms are not present.

## Import (uncharged; strip stayed at 2)

- Rich UTF-8 BOM file (share pair, CJK `東京 花子`, Arabic `مريم حسن`, José García, formula name, early arrival, leap): "8 rooms imported." After pairing, tiles **7 rooms, 16 room nights, peak 5** on 2026-10-16. Night table: 10-15 1/1, 10-16 5/6, 10-17 5/6, 10-18 3/4, leap 2 nights. Independent sum matches. Survived reload.
- Semicolon + `Nom`: "The file is missing the required column: Guest." Aliases include Name / Occupant, not Nom or Nombre.
- Odd dates: "1 rooms imported, 5 rows skipped." Only the ISO row was kept. `01/02/2026`, `10/16/26`, `5:30`, same-day and reversed rows were skipped with "must be a date written year-month-day." Safer than a silent MM/DD swap.
- 120 rows: imported in about 3 s, tiles **120 rooms, 280 room nights, peak 120** on 2026-10-16; 16th and 17th 120/120, 18th 40/40. No crash.
- Arrival times: the import time parser pads `5:30` to `05:30`. The arrivals board regex then accepts it. The live `type=time` control accepts `05:30` and does not keep a bare `5:30` string. This is not the #166 / #168 bare-time trap for imported times.

Suggested direction: accept Nom / Nombre (or document the required header). Show Notes on the row. Add cutoff / confirmation only if hotels actually need them on this file. Do not use the word "free" in new copy.
