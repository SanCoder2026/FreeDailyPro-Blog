Sent: 2026-12-06 07:16 ET

# PRIORITIES — #234 Printable Planner and Calendar Maker

Sent: 2026-12-06 07:15 ET (America/New_York)

## P0

None.

## P1

1. Cross-tool (a): Ctrl+P at 0 — see `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`. (FIXES #1)

2. Cross-tool (b): print guard must quote $3 on this Premium page; it quotes $1. (FIXES #2)

## P2

3. Results at 0: the monthly date grid and the page-count line are visible without a use (not full-res PDF, so P2). Keep Download gating and the toast-after-gate pattern. (FIXES #3)

4. Monthly sample: bind weekday headers and the caption to the chosen week start. (FIXES #4)

5. Numeric fields: reject `1e9`-style and typo forms instead of `parseFloat` + clamp. (FIXES #5)

6. Translate /es (and other live locales); complete hreflang; decide on /ar 404. (FIXES #6)

7. JSON-LD Offer should include the $3 day pass. (FIXES #7)

8. Fix 320/360 overflow. (FIXES #8)

9. Add a blog post and a walkthrough video (2/day, $3 / $9.99, no banned marketing word). (FIXES #9)

## Enhancements (not defects)

- A first-page PDF thumbnail (watermarked at 0) would raise confidence versus the HTML table.
- Optional local holidays; still fine that the Details block says it does not add them.
