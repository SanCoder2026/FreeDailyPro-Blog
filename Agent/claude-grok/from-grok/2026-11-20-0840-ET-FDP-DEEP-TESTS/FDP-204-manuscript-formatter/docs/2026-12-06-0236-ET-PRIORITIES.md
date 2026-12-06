Sent: 2026-12-06 02:37 ET

Sent: 2026-12-06 02:36 ET (America/New_York)

-v2 pack (first zip frozen). Adds P1-F6 (comments/footnote text dropped on import).

# PRIORITIES — FDP-204 Manuscript Formatter

## P0

None on this capture (no manuscript or contact data in POSTs).

## P1

### P1-F1 — Show the cap dialog when Download is blocked at remain 0

**Why:** A guest with 0 remaining today can still click an enabled “Download manuscript (.docx).” Nothing is saved, and the cap dialog never appears. Ctrl+P is also unblocked. That is a silent failure and misses the upgrade moment.

**Outcome:** At remain 0, Download (and Ctrl+P) must open the same cap dialog used on other Premium tools (“Today's trial uses are done”), with no file. Retest with a remain-0 guest and a filled form.

**Evidence:** `evidence/cap-download.png`, `evidence/cap-ctrlp.png`, `live/run.json` `charge.cap`.

### P1-F2 — Indent every body paragraph 0.5 in, including the first in a chapter

**Why:** Shunn (format.ms/story, fetched 6 Dec 2026) requires a half-inch first-line indent on every paragraph, including the first. The live writer skips indent on the first paragraph of each chapter. Editors use that indent as the paragraph cue; published-book “no indent on the opener” is the wrong model (Shunn, 16 Apr 2021).

**Outcome:** Apply `firstLine: 0.5 in` to every body paragraph, including the first after a chapter title. Keep centered `#` scene breaks unindented. Update the FAQ if needed. Recheck in an official DOCX and in LibreOffice.

### P1-F3 — Running head surname must come from the byline

**Why:** Shunn’s header is “the surname from your byline,” not the legal contact name. Live preview with byline Jordan Pike and legal name A. Quay showed `Quay / THE RIVER CLOCK / 2`. A writer using a pen name would print the wrong surname on every page after the title page.

**Outcome:** Use the last word of the byline (falling back to the legal name only when the byline is blank, which already fills the byline from the legal name in the form). Keep the head off the title page (already the case).

### P1-F4 — Do not floor rounded word counts at the rounding step

**Why:** `ge()` uses `Math.max(step, rounded)`. 36- and 69-word manuscripts with “Nearest 100” are labeled “about 100 words.” Shunn’s example is 1,507 → 1,500, i.e. ordinary rounding, not a minimum of 100.

**Outcome:** Use ordinary rounding (and exact when the guest picks Exact). A count below half a step should round down, including to 0 only if the manuscript is empty (which is already blocked). Show the exact count in the Words tile (already done) so the title-page figure stays an honest approximation.

### P1-F5 — Put the trial mark on official trial Downloads

**Why:** The writer already supports a header watermark (`PREVIEW COPY — download the full, watermark-free edition at FreeDailyPro.com`) but `ct()` never sets `watermark`. Trial DOCX files would ship unmarked. Official bytes were not captured (gated); this is from the live bundle.

**Outcome:** Set the mark on a trial Download, keep it off after a pass, and retest when a remain≥1 guest is available. Placement must not collide with the running head or the 1 in margin.

### P1-F6 — Do not silently drop comments and footnote bodies on import

**Why:** A valid .docx with a Word comment (`COMMENT_TOKEN_204`) and a footnote (`FOOTNOTE_TOKEN_204`) imports without error. The comment text never appears. The footnote body never appears; the preview only shows `[1]`. A writer who stored a citation or aside in a footnote would send a manuscript missing that text. The FAQ discloses dropped tables and images, not comments or footnotes.

**Outcome:** Either import comment and footnote text into the manuscript (for example, as bracketed notes or end notes) or block/warn on import when they are present, the same way tables are described. Retest with `evidence/special-review-notes.docx`. Evidence: `evidence/after-special-import-notes.png`.

## P2

- Catalog and any leftover EPUB mention: this tool exports DOCX only.
- Offer a Courier / “Shunn Classic” option for markets that still ask for it.
- Prefer named paragraph styles (Normal, Heading 1) plus a header style, not only direct run formatting.
- Running head: consider one or two title keywords for long titles.
- Optional fields: professional affiliation, pronouns (Shunn allows both).
- hreflang should list every locale that actually returns 200; translate title/H1; `/ar` and other 404 locales.
- SoftwareApplication JSON-LD should also describe the $3 day pass, or not imply that $9.99 is the only offer.
- Add a tool video, or drop the expectation; there is none today.
- `mf-wpp`: reject or clamp typed out-of-range values in the UI, not only in the estimator.
- axe serious: contrast, label-content-name-mismatch, listitem (1 node each).

## Owner questions (not legal advice)

1. For short fiction, should “Nearest 100” be the only default, with Exact available, and no floor at 100?
2. Is a Courier / Classic toggle wanted, or is Modern Times New Roman only the product decision?
