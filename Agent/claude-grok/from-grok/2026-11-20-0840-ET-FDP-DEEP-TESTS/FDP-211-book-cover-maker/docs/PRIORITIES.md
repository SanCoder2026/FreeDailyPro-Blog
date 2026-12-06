Sent: 2026-12-06 04:06 ET

Sent: 2026-12-06 04:06 ET (America/New_York)

# FDP-211 priorities — Book Cover Maker

P0 first, then P1, then P2. Owner policy items are questions, not instructions to change legal copy.

## P0

None confirmed. Default and 300-page KDP wrap sizes match live G201953020 and #207.

## P1

1. **Trial mark sits inside the front-cover trim.** Shared ToolPage `ea()`: on a 9.25 in-tall wrap the badge margin is 14 pt ≈ 0.194 in, so the mark starts about **0.069 in inside the front trim**, inside KDP’s 0.25 in unsafe zone. G201953020 also tells authors to remove software references before upload. A “print-ready” PDF that still carries “Created with FreeDailyPro.com” on the trimmed front can be rejected or can mislead. Same geometry as #200 / #207. Official PDF UNVERIFIED-GATED; evidence `analysis/offline-cover.json` (`trialMark`) and `analysis/badge-geometry-207.json`.

2. **Lulu preset still uses the KDP white factor and allowance 0** (same P1 as #207). Live UI, platform Lulu, 300 pages 6×9: spine **0.676**, wrap **12.926**. Official Lulu is `(pages/444)+0.06` = **0.7357**, wrap **12.9857**. Cite https://help.api.lulu.com/en/support/solutions/articles/64000254616-how-is-spine-width-calculated- . Evidence: `evidence/lulu-300.png`, `analysis/offline-cover.json`.

3. **No per-trim KDP maxima** (same P1 as #206 / #207). Live: 672 pages at 8.5×11 white produced **18.763 × 11.250**, spine 1.513, and no cannot-be-printed warning. G201857950 caps several large and square trims at **590**. Evidence: `evidence/pages-672-8511.png`.

## P2

4. The exported PDF is a 300 dpi RGB JPEG (quality 0.95) with no fonts. KDP says images should be in CMYK and fonts should be embedded. Rasterising avoids a missing-font reject, but there is no CMYK path and JPEG can soften type. Official file UNVERIFIED-GATED; this is from `BookCoverMaker.tsx` (`embedJpg`, page size `coverWidthIn*72`).

5. No low-resolution warning. An 8×8 px PNG was accepted. HEIC is correctly rejected. 25 MB cap works.

6. Typo set is silently coerced: `4.200` → 4 pages, `10-20` → 10, `49,99` → 49, `-1`/`0` → 1, `7.5` → 8, `1e9` → 1e9 then a blank facts line. Trim `4.200` becomes 4.2.

7. Spine-text warning is silent at 79 (`pages < 79`), while G201857950 says “more than 79” and Cover Creator uses 80. Practical impact is low on white paper, because the 0.25 in text floor already leaves the spine blank until about 111 pages.

8. Save book project at 0 is unmetered and writes `coverWrap: null` — the Cover Maker `read()` hook never fills the wrap geometry `bookProject.ts` describes. Ctrl+P is not capped. `es`/`fr` stay in English; `/ar` is 404. Mobile overflow 9 px / 17 px. YouTube walkthrough missing. JSON-LD Offer is monthly only. No dedicated cover-maker blog; the sibling spine post is not linked from this page and does not state 2/day or $3 / $9.99. No groundwood paper; no RTL front/back flip (G201953020 puts the front on the left and the barcode lower-left for RTL).

## Suggested order of work

Move the trial mark out of the trim first, then fix Lulu and the per-trim maxima (shared `bookSpine` — those two also close #207). Then the low-res warning, typo rejection, `coverWrap` on Save, and the blog / video / locale follow-ups.

## Owner questions

- Should Save book project at 0 remaining be capped, as Download is? (Same pattern as #206–#210; not a revisit of same-visit Download-after-Make.)
- Preferred trial-mark placement on a print wrap: bleed only, or omit the mark on the PDF the author uploads?
- Warn at pages ≤ 79 to match “more than 79” / Cover Creator 80, or keep “at least 79”?
- Is the $9.99 / $3 Premium price meant to sit below Canva / BookBrush as a sized typographic starter, or should CMYK and template depth be in scope before the price is treated as justified?
