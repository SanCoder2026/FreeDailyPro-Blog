Sent: 2026-12-06 03:33 ET

Sent: 2026-12-06 03:33 ET (America/New_York)

# FDP-207 Book Spine and Cover Size Calculator — priorities

Live URL: https://www.freedailypro.com/tool/book-spine-calculator
Professional tool, 10 trial uses/day, $1 Day Pass, $4.99 monthly. Guest test 6 Dec 2026, America/New_York.

No confirmed P0. Official PDF/PNG and remain ≥ 1 charging were GATED (fresh guests opened at 0 remaining).

## P1 — fix first

1. **Lulu preset uses the KDP spine, not Lulu’s formula.** Selecting Lulu on a 300-page 6 × 9 white book still shows spine 0.676 in (allowance 0, thickness 0.002252). Lulu’s published perfect-bound formula is `(pages / 444) + 0.06 in` = 0.736 in, wrap 12.986 × 9.25 in vs the tool’s 12.926 × 9.25. Source: Lulu Developer Portal, fetched 6 Dec 2026. Apply the Lulu formula (and 460 PPI + 0.06 for magazine/comic paper) when the platform is Lulu, or put 0.06 in the allowance and say so. Evidence: `evidence/lulu-300.png`, `analysis/platforms.json`, `cites/lulu-spine-width.html`.

2. **KDP page maxima are paper-type only.** 672 pages at 8.5 × 11 white and 600 pages at 8.5 × 8.5 white produce a wrap and no warning. Live KDP G201857950 caps those trims at 590 white (550 cream). The warning text already mentions a lower limit on some large or square trims but does not apply it. Shared with #206; more serious here because a template can be downloaded. Apply G201857950 per trim and paper (including 8.25 × 6 / 8.25 × 8.25 at 800/750). Evidence: `evidence/max-8511-672.png`, `evidence/max-8585-600.png`.

3. **Spine-text warning is silent at 79 pages.** 78 warns “Under 79 pages…”; 79 and 80 do not. Code is `pages < 79`. The same KDP G201953020 page also says “We only print spine text on books with more than 79 pages” and sets Cover Creator / Cover Studio at 80. Warn (and set the template `noSpineText` flag) when pages are 79 or fewer, unless the owner prefers the “at least 79” wording also on that page. Evidence: `evidence/pages-78-warning.png`, `evidence/pages-79.png`, `cites/kdp-spine-text-79-quotes.txt`.

4. **Trial mark sits inside the front-cover trim / unsafe zone.** For the default 12.9256 × 9.25 in wrap, the ToolPage mark is 20 pt tall with a 14 pt (0.194 in) margin from the media bottom-right. Bleed is 0.125 in, so the mark is about 0.069 in inside the front trim, inside the 0.25 in unsafe zone. Official PDF was GATED; this is code-level. Move the mark outside the trim and the safe area, or off the wrap. Confirm on a real PDF when remain ≥ 1. Evidence: `analysis/badge-geometry.json`.

## P2 — next

5. **IngramSpark preset is the KDP factor.** Honest “use the Cover Template Generator” copy, but third-party 2026 checks of Ingram’s own calculator (for example 0.629 in at 300 white pages) differ from 0.676 in. Consider Ingram paper PPI or measured generator values, plus Ingram’s 48-page paperback spine-text threshold.

6. **Decimal display differs from #206.** Same module: this page shows 0.527 / 0.585 in for 234-page white / cream; the #206 strip showed 0.53 / 0.58. Pick one display rule across the book tools.

7. **Mobile overflow.** 320 px: 9 px; 360 px: 17 px; 390 px: 0. Likely site chrome. Evidence: `evidence/mobile-320.png`, `evidence/mobile-360.png`.

8. **Locales.** `/es` and `/fr` set `lang` but the H1 and tool body stay English. `/ar` 404s and is not in hreflang.

9. **JSON-LD Offer** lists $4.99 / month only, not the $1 Day Pass shown on the page.

10. **No product YouTube video** (channel footer only).

11. **Related chips** omit Book Page Count Estimator, Book Cover Maker and ISBN Checker, which tools.csv lists as related.

12. **axe** mobile 390: two color-contrast (serious) nodes. Desktop was clean.

13. **Save book project** works at 0 remaining and is unmetered. **Ctrl+P** does not open the cap dialog. Owner-policy questions; same pattern as #206.

14. **Code-level charging risk:** `logUsageNow()` already runs, then ToolPage’s download helper may log again. Unverified at remain ≥ 1. Check a first PDF click for two `usage.log` POSTs when a guest has uses left.

## Enhancements (not defects)

- Hardcover is correctly declined; a later hardcover mode would need each platform’s board/hinge table, not the paperback formula.
- A “compare with the official template” checklist after download would reinforce the existing disclaimer.
- Lulu safety margin is 0.5 in (vs KDP 0.25 in); the dashed guide is 0.25 in for every platform.

## Do not

- Do not merge this tool with #206, Book Cover Maker, or the Print Royalty Calculator.
- Do not remove the tool.
- Do not treat open-at-0 as a double charge. Record GATED and retest charging when the trial pool has remaining uses.
