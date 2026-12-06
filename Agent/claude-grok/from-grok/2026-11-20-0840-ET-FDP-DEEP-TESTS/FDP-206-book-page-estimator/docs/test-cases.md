Sent: 2026-12-06 03:06 ET

Sent: 2026-12-06 03:05 ET (America/New_York)

# FDP-206 test cases (executed)

## Page and engines
- Fetched live page, BookPageEstimator-C-12RBs-.js, bookPageEstimate-DIak_83k.js, bookSpine-iDPjY9gU.js, BookProjectBar-gXadjr13.js, printRoyalty-DPIAs9Z1.js.
- Replicated the maths in scripts/analyze206.py. FAQ 80k MATCH true (234 / 210-258; fonts 226 / 234 / 258).

## KDP cites (6 Dec 2026)
- G201953020 spine factors (white 0.002252, cream 0.0025, standard color 0.002252, premium color 0.002347).
- G201857950 paperback min/max by trim, including 8.5x11 / 8.5x8.5 590 and 8.25-inch 800/750.

## Guest Playwright (scripts/px206.js, px206b.js, px206c.js, px206d.js)
- Defaults in Chromium and Firefox: 234 / 210-258 / 413 wpp / spine 0.53 and 0.58 / $3.81.
- Fonts, pages-to-words (300 to 107,301), typo set on #words and #font, 80.000 / 1,000 / 80 000 / 1e9.
- 8.5x11 at 420k / 500k / 700k words (570 / 672 / 924 pages) and the max warning.
- Copy one-use-per-visit (10 to 9, second click unmetered) with clipboard permission.
- Cap at 0 on Copy; Ctrl+P and beforeprint not capped; Save at 0 downloads book.book.json.
- Payment: Quick Buy to Day Pass $1 email modal; stopped; no card.
- Privacy POST survey; mobile 320/360/390; locales /es /fr /ar; axe desktop and 390; Firefox smoke.
- #201 unmetered preview matrix: 6x9 Times 11 and 12, 5.5x8.5 Times 11, 8.5x11 Times 11, 6x9 Helvetica 11. Download not clicked.

## Competitors
- KDP cover-templates (200), BookBaby book-formatting + support 205518188 (200), Reedsy Studio and "how many words in a novel" (200). Guessed BookBaby/Reedsy estimator URLs 404.

## Not run / not needed
- Admin, payment completion, API/MCP, ad clicks, owner sign-in. This tool's desk is not Workflow-gated.
