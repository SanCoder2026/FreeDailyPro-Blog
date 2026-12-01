Sent: 2026-12-01 16:15 ET

# F6 — Cross-tool findings (reproduced / not reproduced / N/A)

| Finding | Result on #175 |
|---|---|
| European and odd number misreads in occupancy, nights, rooms, rate and count boxes | **Reproduced on plus-ones (P1) and labels copies (clamped).** Rooming has no rate / nights / occupancy box; computed nights were independently correct. Plus-ones: `49,99`→499, `1,5`→15, `4.200`→420, `7.5`→75, `1e9`→19, `10-20`→102, `€10`→10, `-3`→3. Labels copies: `49,99`→4999 then clamped at 500. Import integer parser rejects several of those plus-ones strings (form and import do not parse the same). |
| Date and time misreads (MM/DD vs DD/MM, impossible, checkout before check-in, same-day, leap, DST, year boundary, nights off by one, UTC today, Excel, bare `5:30`) | **Mostly not reproduced / safely rejected.** Add rejects same-day and reversed dates. Leap import 2028-02-28 to 2028-03-01 = 2 nights. Year-end formula = 3 nights. CSV non-ISO dates are skipped, not swapped. No default "today" on this form, so the #174 UTC-ahead expiry is **N/A**. Import time `5:30` is padded to `05:30`; the `type=time` control keeps `05:30` and does not store a bare `5:30`. |
| CSV import quirks (BOM, quoting, semicolon, Nom/Nombre, formula cells) | **Partial.** BOM and formula names import. Semicolon + `Nom` is rejected (missing Guest), same as #171. Formula cells are stored as the guest name. |
| Non-Latin names as images or dropped | **On-page: not dropped** (東京 花子, مريم حسن, José García, Fatima Al-Sayed are text). Official PDFs on this URL were Latin-only; CJK as a readable PDF image was reproduced on the same `reportPdf` in #171. File names are fixed (`rooming-list.pdf`, `arrivals-departures.pdf`). |
| Long lists | **Not a failure:** 120 rooms imported in about 3 s; tiles 120 / 280 / peak 120 matched independent maths. |
| Word `nodebuffer` | **N/A** — no Word button. |
| Form lost on reload / crash on odd saved data | **Not reproduced.** Rich import (7 rooms / 16 room nights / peak 5) survived reload. 120-row import did not crash. |
| Cap dialog and trial mark; sign-in-name exemption | Mark **reproduced** on both official trial PDFs (bottom-right pill). Cap dialog **reproduced** at 0 uses on Save: "Today's trial uses are done", $3 / $9.99, mark-removal sentence for a pass. Sign-in-name mark exemption UNVERIFIED (R5). |
| Mark badge covering last row / footer / totals / page number | **Not reproduced** on these one-page official PDFs. |
| Limit bypass via Ctrl+P | **Reproduced** — 120 / 280 / 120 tiles and the night table printed on 8 Letter pages, no mark, plus chrome and the pass-key warning. |
| My event bar, pass-key warning, read/write, Save | **Reproduced.** Bar and pass-key warning are present. After sample, the same tab opened Rooming List Planner #171 with Maya / Harbour / Sample offsite and Guest List Tracker #168 with all eight guests and 4 "Need a room." Event Budget Planner and Event Profit Ledger showed Project: Sample offsite (no guest names on those landing screens). `/tool/event-closure-report` is the wrong slug (404); use `event-closure-report-maker` on rerun. Sample, import and add-from-guests do not cost a use. Save is metered in code and was locked at 0 (cap dialog). |
| Sample | **Reproduced** — Sample offsite, Harbour Hotel, Maya King 2 nights, Fatima+Lukas Twin share 2 nights, Amara Accessible king 1 night; 3 rooms, 5 room nights, peak 3; 4 arrivals on 12 November. Guide still describes Fatima as missing. |
| Mobile overflow, /ar 404, English locales | **Reproduced.** |
| Per-file / per-click charging; preview charged | **Partial, live:** rooming PDF 1, arrivals PDF 1, re-download not spent, Copy 0 when unknown (even at 0 uses), rooming template 0, sample 0, labels preview / fill 0, Save locked at 0. Labels PDF, CSV, Excel, guest blank CSV, re-download UNVERIFIED-GATED. |
| Header or footer collisions | Mark does not collide with the list on the official one-page PDFs. Ctrl+P includes site chrome and the pass-key warning. |
| Wrong blog or FAQ sentences | **Partial.** The official guide correctly says this is Premium with 2 trial uses and that Copy is not metered (verified for unknown). The Fatima sample walkthrough is stale. Several name-like slugs 404. FAQ charging and storage sentences are fair for what was clicked. "2 trial usages" would have been right here; the live sentence is "2 trial uses a day." |

Maths detail (live official = independent): sample share pair + Amara 1 night + Maya 2 nights → **3 rooms, 5 room nights, 4 guests**, peak 2026-11-12 with 3 rooms (4 guests), 13 November 2 rooms (3 guests).
