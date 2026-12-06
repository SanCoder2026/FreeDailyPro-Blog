Sent: 2026-12-06 04:30 ET (America/New_York)

# FDP-214 reproduce steps — Invitation Maker

Guest only. Open https://www.freedailypro.com/tool/invitation-card-maker in a fresh profile with service workers blocked. Do not complete payment, do not use Admin, do not click ads.

## P1 — Ctrl+P at 0 and $1 print-guard

1. Open the tool when the strip reads “Trial: 2 uses/day · 0 remaining today” (or exhaust the Premium pool). Confirm `usage.check` returns `allowed: false`, `limit: 2`, `tier: "premium"`.
2. Click **Download PDF (A4)** or **Save project**. Expected (already true): cap dialog, 2 Premium trial uses, Day Pass $3, monthly $9.99, no file.
3. Press Ctrl+P (or Cmd+P). Current: no cap dialog. Print preview / Playwright `page.pdf` shows only “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.”
4. Expected: the same cap dialog as Download / Save; any print-guard string on a Premium tool must quote **$3**, not $1; the card must not print.

Evidence: `evidence/export-pdf-a4.png`, `evidence/save.png`, `evidence/ctrl-p.png`, `official/playwright-print-css-layout.pdf` (sha256 `3f7e75ba90c6e3a414eb7d2ebf3f47451b1a59c5978c019345f89e14172ebdc2`), `analysis/print-guard-snippet.txt`, `now/desktop-1-usage.json`.

## P1 — YouTube copy

1. Open https://www.youtube.com/watch?v=CHqcfo6aFyo.
2. Current title is the one recorded in `cites/youtube-CHqcfo6aFyo-description.txt` and flagged in tools.csv (`video_title_has_free` = y).
3. Current description talks about daily uses with no account and does not mention 2 uses/day or $3 / $9.99 (full text in the cite file).
4. Expected: 2 trial uses/day and the Premium prices, without the banned marketing word in the title or description.

Evidence: `cites/youtube-CHqcfo6aFyo-description.txt`.

## P2 — trim width `10-20`

1. In **Finished width (in)** type `10-20` and click **Download print-shop PDF**.
2. Current: `parseFloat("10-20")` is 10, which is in the 2–24 range, so the tool proceeds (at remain 0 it opens the cap; at remain ≥ 1 it would build a 10 in-wide PDF). There is no format error.
3. Expected: reject the typo or ask the visitor to confirm 10.

## Official A4 already captured

File: `official/firefox-a4-invitation.pdf` (same bytes as the browser name `maya-patel-&-你好-🎉-عالم-invitation.pdf`), sha256 `ab54246cb17b5e37602ad487502f719ead74938b51992526b9f5bae6edab54dc`, 386,361 bytes. Render: `evidence/official-a4-render.png`. Remain was 2 on Firefox device `28a5902e-c5d2-4566-8af0-c87252682aaf:premium`.

## Charging retest when remain ≥ 1

1. Download PNG once, then download the same PNG again in that visit — a second charge is a bug.
2. Also take Letter PDF, print-shop PDF at 5 in (check TrimBox / BleedBox / 0.125 in bleed / trial-mark placement), and the .ics (floating `20261119T183000` for a 6:30 PM event, end +2 h, `TRIGGER:-P1D`).
3. A first Download after the preview is already on screen, in a visit that has already taken a use, is unmetered and intended.
