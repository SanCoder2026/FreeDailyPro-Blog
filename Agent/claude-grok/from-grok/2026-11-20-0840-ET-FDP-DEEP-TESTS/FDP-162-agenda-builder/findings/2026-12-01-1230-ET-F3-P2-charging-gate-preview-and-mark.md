Sent: 2026-12-01 12:31 ET

# F3 · P2 · Charging (same file charged twice, Save project charged), Save project locked at 0, the preview image, and the mark over page numbers · 2026-12-01 12:30 ET

**Real (verified 12:20:50–12:21:09 and 12:29:32 ET):**
- One guest went 10 → 5 in five clicks:
  - Download → 9;
  - **the same Download again, nothing changed → 8**;
  - edited title → 7;
  - **Save project → 6** (the JSON project file);
  - Download → 5.
- `logUsageNow` runs before the PDF is built, on every click. There is no same-file key here, unlike the keyed gate in other tools, so a re-download after a lost file costs another use.
- A second guest: 3-page programme → 9; 2-day sample → 8.
- No notice on the page before downloading says the PDF carries the badge; the mark is only named in the cap dialog at 0.

**At 0 uses (verified, real page):**
- **Download programme (PDF)** checks usage twice (`usage.check`) and opens: "You've used today's trial uses · You've used today's 10 trial uses (shared by all Professional Tools). Activate a plan to continue: Monthly for $4.99 gives unlimited use, or a Day Pass for $1 covers 24 hours. Either pass removes the “Created with FreeDailyPro.com” mark from your PDFs and images." No file.
- **Save project** (the user's own project file, which holds the pass key) is **locked behind the cap dialog** ("Today's trial uses are done · Your input stays where it is, but downloading needs a pass…"). No file is saved. The project lives only in this tab, so at 0 uses the user cannot keep the work when they close the tab. This is the #158 "Back up locked at 0" pattern (reproduced; Q3).
- Quick Buy → "Day Pass, $1 · Enter your email and go straight to payment…" (stopped).

**Preview image (#159 pattern, partly reproduced):**
- The on-page preview is a 480 × 621 px JPEG of page 1 of the real programme, without the mark, with readable times and titles.
- Ctrl+P prints it (about 4 × 5 in on page 2 of the print-out), and it can be saved from the page.
- For a one-page agenda, that is the full programme without a use or the badge. It is low-resolution and page 1 only (Q4).

**Mark (verified on real files):**
- `agenda-builder` contains none of the exemption words, so all 6 real PDFs carry the “Created with FreeDailyPro.com” badge bottom right (text at x 472–590, y 762–773 pt top-down on Letter).
- The footer line (footer text + "n / N") is centred on the same band.
- On the real 3-page programme with a long footer, the badge covers "ext 12" and the page number "1 / 3", "2 / 3", "3 / 3" on **every page** (`analysis/real-badge-long-footer-p1.png`). A short footer stays clear (`analysis/real-badge-footer.png`). The 150-item sim shows the same over "13" (predicted).
- The last agenda rows end at least 74 pt above the bottom and stay clear.
- Placement fix only: put the page number on the left, or lift the footer above the badge.
