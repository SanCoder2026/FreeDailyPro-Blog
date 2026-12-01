Sent: 2026-12-01 15:01 ET

# F6 — Cross-tool findings (reproduced / not reproduced / N/A)

| Finding | Result on #171 |
|---|---|
| European and odd number misreads in occupancy, nights, rooms, rate and count boxes | **N/A** on the form (no such boxes). Computed nights were independently correct. |
| Date misreads (MM/DD vs DD/MM, impossible, checkout before check-in, same-day, leap, DST, year boundary, UTC today, nights off by one, Excel, `5:30`) | **Mostly not reproduced / safely rejected.** Add rejects same-day and reversed dates. Leap 2028-02-28 to 2028-03-01 = 2 nights (includes 29). Year 2026-12-30 to 2027-01-02 = 3 nights. CSV non-ISO dates are skipped, not swapped. No default today, so UTC-ahead is **N/A**. No official Excel. |
| CSV import quirks (BOM, quoting, semicolon, Nom/Nombre, formula cells, duplicates) | **Partial.** BOM and formula names work. Semicolon + `Nom` is rejected (missing Guest). Formula cells are stored as the guest name and escaped on export. |
| Non-Latin names as images or dropped | **Reproduced** in the official PDF (CJK as a readable image). CSV and the page keep CJK/Arabic/accents as text. File names are fixed (`rooming-list.pdf` / `.csv`). |
| Long lists | **Not a failure:** 120 rows imported in ~21 s, tiles 120 / 280 / peak 120 matched independent maths. |
| Word `nodebuffer` | **N/A** — no Word button. |
| Form lost on reload / crash on odd data | **Not reproduced.** Rooms live in the Event project and survived reload (8 rooms / 21 room nights intact). 120-row import did not crash. |
| Cap dialog and trial mark; sign-in-name exemption | Mark **reproduced** on the official trial PDF (bottom-right pill). Cap dialog not opened (uses were present). Exemption UNVERIFIED. |
| Mark badge covering last row / footer / totals / page number | **Not reproduced** — mark is at the bottom-right, well below the last booking. No page number on the one-page PDF. |
| Limit bypass via Ctrl+P | **Reproduced** — full list and 8 / 21 / 5 tiles printed, no mark. |
| My event bar, pass-key warning, guest list feed, write-back, Save | **Reproduced** bar + warning. "Needs a room but not in the list: Maya Patel, Lukas Meyer, Jordan Lee" after Open rich; Add-from-guests added 2 rooms (Maya, Lukas, 3 nights each, hotel Harbour Hotel) and left the Jordan warning (no dates). Declined Sam was not added. Guest List Tracker opened the same project (4 "Need a room", 4 people coming). This tool writes `data.rooms` (Add and Import uncharged). Save charge UNVERIFIED. |
| Sample | **Reproduced** — Sample offsite, Harbour Hotel, Maya King 2 nights, Fatima+Lukas Twin share 2 nights, Amara Accessible king 1 night; 3 rooms, 5 room nights, peak 3. Blog still describes Fatima as missing. |
| Mobile overflow, /ar 404, English locales | **Reproduced.** |
| Per-file / per-click charging; preview charged | **Reproduced:** re-PDF charged; Copy charged after success; template / Add / Import / sample / from-guests not charged. |
| Header or footer collisions | Mark does not collide with the list (F3). Ctrl+P includes site chrome and the pass-key warning. |
| Wrong blog or FAQ sentences | **Reproduced** — official slugs 404; linked guide has a stale sample and "Copy is not metered" for the Premium app; FAQ implies mutual share. FAQ Save wording is fair here because rooms are in the project. |

Maths detail (live = independent): share pair + early arrival + leap + year end + missing roommate + date-mismatch pair + overlapping second Maya → **8 rooms, 21 room nights, peak 5** on 2026-10-16 and 10-17 (5 rooms / 6 guests), 10-18 4 rooms / 5 guests.
