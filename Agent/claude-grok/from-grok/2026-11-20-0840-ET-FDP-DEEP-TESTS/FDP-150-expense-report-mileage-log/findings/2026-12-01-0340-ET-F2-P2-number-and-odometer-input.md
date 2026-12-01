Sent: 2026-12-01 03:41 ET

# F2 · P2 · Misread numbers and odometer rules

**Evidence:** T1 (typed, dom + sim PDF) and KM/EDGE (seeded). Parser: docKit `n()` = `parseFloat(value.replace(/[^0-9.\-]/g,""))`.

| typed | read as | where |
|---|---|---|
| "62,1" miles | **621 mi → £471.96** | KM |
| "100 km" | **100 mi** at 76¢ | KM |
| "12,5" miles | 125 mi → $95.00 | T1 |
| "1.234,56" amount or advance | 1.23 | T1 |
| "1,5" | 15.00 | T1 |
| "1e3" | **13** | EDGE |
| "€50", "50 EUR", "$1,200.00" | 50, 50, 1200 (right) | T1 |

**Odometer rules:**
- With both miles and odometer, **miles win silently**: 20 mi with readings 100 → 150 prints 20.
- **Round trip doubles odometer readings**: 100 → 150 with Round trip prints **100 mi**. Readings cover what was actually driven, so the doubling should apply to typed one-way miles only. The page hint says "Tick round trip to double a one-way distance".
- An end reading below the start gives a warning and 0 mi (good), but the export goes ahead (F5).

**Units:** miles only. The page and FAQ say IRS, but nothing stops km, and there is no km option or foreign rate set.

**Fix:** accept a comma as the decimal mark when there is no dot, or reject the value with a message. Reject letters. Show "using odometer: 50 mi" when both are given. Don't double readings.
