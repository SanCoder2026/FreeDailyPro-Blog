Sent: 2026-12-01 13:42 ET

# F1 — P1: Move times typo strip writes wrong clock times

**Severity: P1.** A typo in the minutes box can rewrite every start and end on the day to **23:59**. Those wrong times then appear in the preview, survive a reload, and would be written into Excel, CSV, Copy and a printed run sheet. A wrong time on a run-of-show sheet is P1.

## What happens
The minutes box (`Minutes to move`) keeps only digits and a leading minus: `value.replace(/[^\d-]/g, "")`, then `Math.round(Number(T))`. It does **not** parse decimals, European grouping, or scientific notation.

Live (America/New_York, 2026-12-01 13:41 ET), after a correct +15 / −15 round-trip (09:00→09:15→09:00):

| typed | box shows | what it did |
|---|---|---|
| `15` | 15 | Welcome 09:00–10:30 → 09:15–10:45 (correct) |
| `-15` | -15 | back to 09:00–10:30 (correct) |
| `7.5` | **75** | +75 minutes (09:00 → 10:15), not 7.5 |
| `4.200` | **4200** | toast: "Moved by 4200 minutes. 10 times were held at the edge of the day." Every start and end on the day became **23:59** |
| `1e9` | **19** | +19 minutes |
| `1,5` | **15** | +15 minutes |
| `0` | 0 | refused: "Enter the minutes to move, such as 15 or −30." |
| `abc` | (empty) | same refusal |

The 4.200 case is the severe one: 4,200 minutes is 70 hours, so the clamp at 00:00–23:59 pins **every** clock on that day to 23:59 (the code increments a clamp counter per start and per end). Preview after reload still showed four sessions at 23:59–23:59. The Ctrl+P print at 0 uses also showed 23:59–23:59 (form inputs printed as 11:59 PM in the en-US time control).

`7.5`, `1e9` and `1,5` are the same class as #158 / #164 (European or odd number misreads). They do not jump to 23:59 on their own, but they still shift the day by the wrong number of minutes.

## Why it is P1
Organisers type "4.200" or "7,5" meaning a short delay or a European decimal. The tool silently strips separators and moves the whole day, then exports those times. Independent maths for a true 4,200-minute shift also clamps to 23:59 — the arithmetic of the clamp is consistent; the **parse** is wrong.

## Suggested fix (not visible copy)
Parse the minutes box as a real number (accept `7.5` and `1,5` as 7.5 / 1.5 minutes, or refuse them with the same "enter the minutes" toast). Do not treat `4.200` as four thousand two hundred. Cap the accepted range to a sane window (for example ±12 hours) and refuse 0 / non-numeric input as it already does. Keep the documented edge-of-day clamp for a genuine large shift.

## Evidence
- `live/dom/dom.json` → `move15`, `moveBack`, `move75from75typed`, `moveTypos`
- `live/dom/built.png`, preview after reload in `afterReload`, `live/dom/ctrlp-print.pdf`
- `now/js/EventDaySchedule.pretty.js` (strip) and `sessionOps` `g()` (clamp)
- `analysis/independent-check.json` (`moveparse 4.200` → 4200; `move 09:00+4200` → 23:59)
