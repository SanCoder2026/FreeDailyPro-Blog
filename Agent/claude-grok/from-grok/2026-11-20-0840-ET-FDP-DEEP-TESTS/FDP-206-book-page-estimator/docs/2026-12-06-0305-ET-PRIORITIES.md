Sent: 2026-12-06 03:06 ET

Sent: 2026-12-06 03:05 ET (America/New_York)

# FDP-206 priorities

## P0

None.

## P1

1. **Per-trim KDP page maxima are missing.** The warning only appears when pages are greater than 776 (cream type-only max). Live G201857950 (fetched 6 Dec 2026): 8.5x11 and 8.5x8.5 white 24-590, cream 24-550; 8.25x6 and 8.25x8.25 white 24-800, cream 24-750. Live guest: 500,000 words at 8.5x11 gives 672 pages, no warning. A user can plan one volume or a cover that KDP will not print.
2. **Royalty blog worked example is stale.** `/blog/calculate-paperback-print-cost-and-royalty` still says default 80,000 words / 6x9 / 11 pt / 25 recto chapters give 228 / 256 / 282 pages and $3.74 / $4.07 / $4.38 print cost. Live tool and on-page FAQ: 210 / 234 / 258 and $3.81 typical.
3. **Likely range missed real #201 layouts** at the same word count and typography: 8.5x11 Times 11 pt was 102 pages vs range 118-148; 6x9 Helvetica 11 pt was 202 vs range 220-272. Taking the estimate (or even the low end) to a cover calculator can produce a spine that is too wide.

## P2

- Spine strip uses 2 decimal inches (0.526968 shown as 0.53). KDP publishes four-decimal factors; the helper already rounds to 3.
- Shared spine-text warning uses pages < 79; KDP requires more than 79, so 79 is silent. This page does not show that warning (sibling calculator).
- Number typo/locale set: `80.000` becomes 80 and 42 pages; `4.200` accepted as 4.2; `1,000` / `49,99` / `80 000` rejected; `1e9` accepted as a billion words.
- Save book project is unmetered and works at 0 remaining.
- Ctrl+P / beforeprint is not capped. No Print button.
- Locales: /es and /fr stay in English; /ar 404.
- Mobile horizontal overflow: 9 px at 320, 17 px at 360.
- axe: aria-valid-attr-value on the tab aria-controls id; mobile color-contrast (2 nodes).
- JSON-LD Offer is $4.99/month only (no $1 Day Pass).
- FAQ says "roughly 410" words per page; the live figure is 413.
- No product YouTube video.

## P3 / notes

- Standard vs premium color spine factors are correct; do not "fix" standard color to 0.002347.
- 6x9 and 5.5x8.5 Times layouts in #201 stayed inside the range (typical ran high; 6x9 11 pt sat on the low bound).
