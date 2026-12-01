Sent: 2026-12-01 03:41 ET

# F3 · P2 · Mileage amounts lose a cent at half-cents

**Evidence:** `analysis/ana150.json`, S50 Mileage CSV recomputed with Decimal ROUND_HALF_UP.

| trip | miles | rate | tool | exact | independent |
|---|---|---|---|---|---|
| 2026-06-24 | 41.40 | 72.5¢ | $30.01 | 30.015 | $30.02 |
| 2026-06-12 | 68.60 | 72.5¢ | $49.73 | 49.735 | $49.74 |

- S50 business mileage: page and PDF $1,630.94; independent **$1,630.96**.
- Cause: `Math.round(miles * (rate/100) * 100) / 100` in binary floating point (30.015 is stored as 30.01499…).
- At 72.5¢, any odd tenth of a mile ending in 2 or 6 hits a half-cent.
- All other cases (R1, S200, SPEC, LONG, EDGE, KM) matched exactly.
- **Fix:** compute in integer tenth-cents, or use a decimal half-up helper.
