Sent: 2026-12-01 16:15 ET

# F1 — P1: plus-ones typo inflation

## What happened

The Guest step plus-ones field (`inputMode: numeric`, placeholder "+0") does this on every keystroke:

```
value.replace(/\D/g, "").slice(0, 3)
plusOnes: l ? Math.min(Number(l), 1e3) : undefined
```

Live typo matrix on Maya Patel's plus-ones, 2026-12-01, America/New_York, **no uses spent** (strip stayed at 2):

| Typed | Stored / shown |
|---|---|
| 49,99 | **499** |
| 1,5 | 15 |
| 4.200 | 420 |
| 7.5 | 75 |
| 1e9 | 19 |
| 10-20 | 102 |
| -3 | 3 |
| 0 | 0 |
| €10 | 10 |
| 1,000 | 100 |
| 100% | 100 |

Arrivals counts people as `1 + max(0, plusOnes)` per guest, and that figure is written into the arrivals PDF and CSV ("Pickup people"). A typo of `49,99` would put 500 people on Maya's pickup in a file that can go to a hotel or shuttle. That is the same family of typo misreads as #163–#170 and #173–#174, now on a hotel-facing count.

## Import vs form

Guest import uses `useProject` `re()` (integer, 0–1000) on top of parser `N()`. `49,99` becomes 49.99 and is **rejected** as "must be a whole number". `4.200` is rejected the same way. `10-20` is rejected as out of range. The form and the import do not parse the same.

There is no rooms / nights / rate / attrition box on the Rooming step: nights are computed from ISO check-in and check-out and were independently correct on the official sample (F6). Label "copies" is a separate typo surface: `49,99` showed 4999 then the UI clamped the job at 500 copies (7 × 500). That is messy but it is not a hotel room count.

## Suggested direction

Use the import integer rule on the form (reject punctuation instead of stripping it). Do not use the word "free" in new copy.
