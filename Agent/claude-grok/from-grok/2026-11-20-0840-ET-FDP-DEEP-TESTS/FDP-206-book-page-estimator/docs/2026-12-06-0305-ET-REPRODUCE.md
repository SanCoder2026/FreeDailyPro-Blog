Sent: 2026-12-06 03:06 ET

Sent: 2026-12-06 03:05 ET (America/New_York)

# FDP-206 reproduce

Guest Chrome, America/New_York, serviceWorkers blocked. Open https://www.freedailypro.com/tool/book-page-estimator.

## P1 — no warning at 8.5x11 / 672 pages

1. Set trim to "US Letter (8.5 x 11 in)".
2. Set word count to 500000.
3. Result: 672 pages, range 610-734, and the max warning is absent.
4. Compare with KDP help G201857950: white max 590, cream max 550 for this trim (fetched 6 Dec 2026).
5. 700000 words gives 924 pages; a warning appears, but it cites the 828 white type-only cap, not 590.

## P1 — stale royalty blog example

1. Open https://www.freedailypro.com/blog/calculate-paperback-print-cost-and-royalty.
2. The "From word count to cost" worked example says default settings give 228 / 256 / 282 pages and $3.74 / $4.07 / $4.38.
3. The live estimator at those starting settings gives 210 / 234 / 258 and $3.81 typical.

## P1 — #201 actual below the likely range (8.5x11)

1. In Book Interior Maker, import `corpus/manuscript-80k.md` (25 chapters, 80,000 words).
2. Title page and copyright on; Times; 11 pt; line spacing 1.3; margins 0.75 / 0.75 / 0.875 / 0.625; chapters start on a right-hand page; trim US Letter.
3. Press Build interior (unmetered; do not Download). Preview: "Page 1 of 102" and "102 pages".
4. Estimator at the same typography with front 2 and back 0: typical 134, likely 118-148. 102 is below the low bound.

Helvetica 6x9 at the same settings: #201 = 202 pages; estimator sans range 220-272.

## Copy charging and cap

1. A guest with remain at least 1: first "Copy result with the maths" drops remain by 1; a second click in the same visit does not. Grant clipboard permission or the copy may fail before the count.
2. A guest at remain 0: Copy opens the Professional cap dialog (10 uses, $1 / $4.99). Ctrl+P does not. Save book project still downloads at 0.

## FAQ recompute

Starting settings, 80,000 words: 234 pages, range 210-258. Garamond 226, Times 234, Georgia 258.
