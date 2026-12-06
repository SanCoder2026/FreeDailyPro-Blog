Sent: 2026-12-06 04:12 ET

Sent: 2026-12-06 04:10 ET (America/New_York)

# FDP-212 priorities — User Manual Writer

P0 first, then P1, then P2. Owner policy items are questions, not instructions to change legal copy.

New charging rule from this tool onward: Copy, Save and print each take one use per visit. Save or Ctrl+P working while uncapped at 0 is a defect, not an owner question. This page has no Save or Copy control.

## P0

None confirmed. The template matches its FAQ. XSS is escaped. Print / Save as PDF is capped at 0 remaining.

## P1

1. **Ctrl+P at 0 remaining is not capped, and the print-guard quotes the wrong Day Pass price.** The Print / Save as PDF button correctly calls `logUsageNow()` and, at 0, opens the cap ($3 / $9.99) without printing. There is no KeyP / `beforeprint` hook, so Ctrl+P does not open that dialog. ToolPage function `er()` injects a print stylesheet that hides the page and shows: “Today’s trial uses are used up. Get a **$1** day pass at freedailypro.com to print this.” This tool’s Day Pass is **$3**. The $1 figure is the Professional price and will mislead anyone who prints from the keyboard at the cap. Evidence: `evidence/ctrl-p.png`, `evidence/print-button.png`, `official/playwright-print-css-layout.pdf` (text extracted: the $1 line), `analysis/print-guard-snippet.txt`. This guard is shared, so the $1 string may also be wrong on other Premium tools.

2. **YouTube description still says “10 trial usages every day.”** Video `5f4wXqncT0A` (64 s, uploaded 16 Oct 2026, embedded on the page). The live tool is Premium, 2 uses/day, $3 / $9.99. The description also says the tool “saves it as a PDF,” which is only browser print. The video file was not downloaded (yt-dlp 429 / runtime limits), so any on-screen mention of 10 uses is unverified but the published description is already wrong. Evidence: `cites/youtube/5f4wXqncT0A.description`, `cites/youtube-oembed.json`.

## P2

3. Completeness vs a real manual: no images, tables, page-numbered TOC, specs/warranty starters, ANSI Z535 panels, reorder, or DOCX/HTML/Markdown. The FAQ and “When not to use it” already disclose this. Depth does not justify the Premium price against catalog-maker / magazine-maker or against Document360, ClickHelp, Dozuki and ScribeHow.

4. tools.csv lists `share;save;project-file;copy;print`. Live: Share exists; Save, project file and Copy do not. FAQ is correct.

5. axe: six delete buttons have no accessible name; six section-heading inputs have no label (critical, desktop and 390).

6. Mobile overflow 32 px at 320 (Print / Save as PDF) and 17 px at 360. `es`/`fr` stay in English; `/ar` is 404. No blog. JSON-LD Offer is monthly only. Meta description is short.

## Suggested order of work

Fix the shared print-guard price and cap Ctrl+P first (those ship on every Premium print path). Then correct the YouTube description. Accessibility and the 320 px overflow are next. Deepening vs retiering is a product question.

## Owner questions

- Should this remain a $9.99 / $3 Premium Application with only two trial uses a day, or should it be retiered until it has images, tables, a page-numbered TOC, or a real document export?
- If it stays, which of those features are in scope for a first deepen pass?
