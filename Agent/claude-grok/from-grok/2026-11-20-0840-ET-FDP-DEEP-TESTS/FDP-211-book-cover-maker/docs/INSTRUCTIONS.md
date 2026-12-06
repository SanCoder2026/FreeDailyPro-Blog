Sent: 2026-12-06 04:06 ET

Sent: 2026-12-06 04:06 ET (America/New_York)

# FDP-211 instructions — Book Cover Maker pack

This pack is a guest deep test of https://www.freedailypro.com/tool/book-cover-maker (Premium, 2 uses/day, $3, $9.99, C39). It is for review and a fix pass. Do not treat it as a payment, Admin, or API test.

## How to read it

- `docs/` — this file, the report, priorities, reproduce steps, and the test-case table. Prefixed copies use `2026-12-06-0406-ET-`.
- `evidence/` — screenshots (desktop, typo, uploads, cap, locales, mobile, Firefox).
- `official/` — `book.book.json` from an unmetered Save at 0, plus default facts. Full wrap PDF/PNG/ZIP were not captured (GATED).
- `analysis/` — Playwright summary, typo log, privacy POSTs, offline geometry, JS hashes, usage.check evidence, badge geometry.
- `live/` — page HTML and the small tool JS chunks. The 1.8 MB ToolPage chunk is omitted.
- `src/` — extracted TypeScript for the UI, canvas, shared `bookSpine` / `coverTemplate`, export gate and book project.
- `cites/` — live G201953020, the sibling spine blog, and #207 KDP extracts.
- `scripts/` and `corpus/` — Playwright, offline geometry, and the tiny / transparent / HEIC fixtures.
- `now/` — raw usage snapshots per context.

## Retest after a fix

1. Confirm 300-page 6×9 white still matches #207 (12.926 / 0.676 / 3878×2775) and that factors still match live G201953020.
2. Lulu 300-page 6×9 should become 0.736 / 12.986, not 0.676 / 12.926.
3. 672 pages at 8.5×11 white should warn against the 590 maximum.
4. In a remain ≥ 1 window, download the full-wrap PDF and measure: MediaBox = wrap inches × 72; ≥ 300 dpi; where the trial mark sits relative to the front trim (it must be outside the 0.25 in unsafe zone, preferably in the bleed only); colour space; fonts.
5. A same-visit second download of the same wrap must not take another use. A later visit that re-downloads the same file must not be charged as a new use either. Do not treat a first Download after the wrap is already on screen as a bug.
6. At 0 remaining, Download must cap (including Ctrl+P if print is in scope). Save-at-0 is an owner question.
7. Re-check typo rejection, a low-res image warning, HEIC, and that `coverWrap` is written into the book project on Save.

## Notes

Guest evidence only. The five usage hunts all opened at 0 remaining on the Premium pool. A `/fr` product check organically showed 2 remaining and was not used for a download; the follow-up opened at 0 and was not hunted further. Shared `bookSpine` / `coverTemplate` hashes match #207, so Lulu, per-trim maxima, 79-page warning and trial-mark geometry are the same code path.
