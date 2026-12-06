Sent: 2026-12-06 02:37 ET

Sent: 2026-12-06 02:36 ET (America/New_York)

This is the **-v2** pack. The 02:33 ET zip was not edited.

# INSTRUCTIONS — FDP-204 Manuscript Formatter

## What this zip is

A full 22-check deep test of https://www.freedailypro.com/tool/manuscript-formatter, 6 December 2026, America/New_York, prefix `2026-12-06-0236-ET-`. Live tier was verified as **Premium, 2/day, $3 / $9.99** (not Professional / 10). Official trial Downloads were **UNVERIFIED-GATED** after a reasonable Premium hunt (every guest opened at 0/2 on UTC day `2026-12-6`). Preview, live JS, a valid DOCX import (including comments and footnotes in v2), cap-at-0, payment email prompt, mobile, locales, SEO, blog, and privacy were still completed.

## How to read it

1. `REPORT.md` — verdicts, 22-check table, hashes, what was gated.
2. `PRIORITIES.md` — P1-F1…F5 and P2.
3. `REPRODUCE.md` and `test-cases.md` — exact steps.
4. Evidence: `evidence/` (screenshots, `official-short.md`, `special-review-valid.docx`, `special-review-notes.docx`, `payment-after-click.png`). Raw runs: `live/run.json`, `live/follow.json`, `live/import.json`, `live/v2-follow.json`, `live/privacy/posts.json`. Beautified writer: `src/ManuscriptFormatter-CNQgXFaa.pretty.js`. Shunn short quotes: `cites/shunn-quotes.txt` (the full Shunn PDF is not in this zip; use the URLs).
5. Scripts as listed in `test-cases.md`. `scripts/analyze-docx.py` is ready for official DOCX files when they exist (`live/official/` is empty in this pack).

## How to retest

- Playwright from `/workspace/deep/tools-env/node_modules`. Guest contexts only.
- Premium pool flickered empty (0/2) for every new device in this hunt, as it did for #201 the same night. Hunt; do not invent uses; do not bypass `logUsageNow`.
- When a remain≥1 guest appears, run official unique + uncharged re-download, the 80k file, LibreOffice, and `analyze-docx.py`.
- Per-visit charging is settled. A charged same-input re-download or same-input rebuild is a bug (#203 F2 class).
- Compare typography to Shunn at format.ms/story, not to print interiors (#201) or to Atticus / Vellum.

## Claude must

1. Show the cap dialog (and block Ctrl+P) when Download is used at remain 0; do not leave the button as a silent no-op.
2. Indent every body paragraph 0.5 in, including the first paragraph of a chapter.
3. Build the running head from the **byline** surname, not the legal-name field.
4. Round word counts the ordinary way; do not floor them at the rounding step.
5. Attach the trial mark on official trial Downloads (the unused PREVIEW COPY path is already in the writer).
6. When a Premium guest with uses is available, capture official unique + uncharged re-download, the 80k run, and a LibreOffice / word-for-word pass.
7. On DOCX import, keep comment and footnote text or warn that they were dropped (retest with `evidence/special-review-notes.docx`).
8. Fix the catalog EPUB claim; add or officially drop a tool video; complete hreflang / translate the title if locales are meant to ship.
