Sent: 2026-12-06 03:06 ET

Sent: 2026-12-06 03:05 ET (America/New_York)

# FDP-206 fix brief for Claude

Intent: this tool is the words-to-pages planner authors use before they order a cover or upload to KDP. A wrong page number, a missing "this length will not print" warning, or a stale blog example can send someone to a wrap that does not fit or a volume KDP will reject. Keep the live, unmetered estimate and the one-use-per-visit Copy behaviour. Do not merge this tool with Book Interior Maker, the spine/cover calculator, or the royalty calculator.

## Outcomes

1. **Per-trim KDP maxima.** Use the live English paperback table (KDP help G201857950, verified 6 Dec 2026), not paper-type-only caps. Warn when the estimate (and the high end of the range, if you show one warning) exceeds the max for the chosen trim and paper. Critical examples: 8.5x11 and 8.5x8.5 white 590 / cream 550 / premium 590; 8.25x6 and 8.25x8.25 white 800 / cream 750. Keep the 24-page minimum in the same table. Do not tell a user that 672 pages at 8.5x11 is fine because 672 is under 828.
2. **Royalty blog example.** Update `/blog/calculate-paperback-print-cost-and-royalty` so the default 80,000-word, 6x9, 11 pt, 25 right-hand chapters case matches the live tool: 234 typical, range 210-258, and the print-cost figures that follow from those page counts (typical $3.81 at the current Amazon.com black-and-white regular rule).
3. **Range vs real interiors.** At matched typography, #201 produced 102 pages at 8.5x11 (range was 118-148) and 202 pages at 6x9 Helvetica (range was 220-272). Recalibrate the large-trim and sans-serif models, or widen the stated range, so a typeset of the same settings stays inside "likely." 6x9 Times 11 pt landed on the low bound (202 vs 202-250); do not ignore that either.
4. **Optional, same pass if cheap:** locale/thousands typo messaging (`80.000` currently becomes 80 and 42 pages); cap dialog on Save and on Ctrl+P if product policy requires it; spine strip to 3 decimals; 79 vs "more than 79" in the shared spine helper; English-only locales and /ar 404; tab aria-controls; 320/360 overflow; a short product video or a removed expectation of one.

## Do not

- Do not change standard-color thickness to 0.002347. Standard color is 0.002252; premium color is 0.002347 (KDP G201953020, 6 Dec 2026).
- Do not charge for reading the estimate on the page.
- Do not break Copy's one-use-per-visit behaviour (first Copy charges, a second Copy in the same visit does not).
- Do not put a person's name in the product copy, and do not add wording that the product costs nothing or that it runs without a network connection.
