Sent: 2026-12-06 02:37 ET

Sent: 2026-12-06 02:36 ET (America/New_York)

-v2 pack (first zip frozen). Adds R8 (comments/footnotes import).

# REPRODUCE — FDP-204 Manuscript Formatter

Guest / fresh profile, `serviceWorkers: 'block'`, timezone America/New_York. Do not open Admin, do not pay, do not click ads.

Shunn citations (fetched 6 Dec 2026): https://www.shunn.net/format/story/ , https://format.ms/story , https://www.shunn.net/format/pdf/ManuscriptFormat_ShortStory_WilliamShunn.pdf , https://www.shunn.net/format/2021/04/the_first_paragraph_of_your_manuscript_should_look_like_any_other.html . Short quotes: `cites/shunn-quotes.txt`.

## R1 — Cap dialog missing at remain 0 (P1-F1)

1. Open https://www.freedailypro.com/tool/manuscript-formatter as a Premium guest with **0 remaining today** (the 6 Dec 2026 hunt saw this on every fresh guest).
2. Paste `Cap test paragraph with the token CAP_TOKEN_204.` into `#mf-paste`.
3. Fill Title, Your real name, and a valid Email (required for Download).
4. Click **Download manuscript (.docx)**.
5. Observed: button stays enabled, no file, no cap dialog. Remain 0→0. Screenshot: `evidence/cap-download.png`.
6. Press Ctrl+P. Observed: no cap dialog. `evidence/cap-ctrlp.png`.
7. Expected after a fix: cap dialog, no file, including for Ctrl+P.

## R2 — First paragraph not indented (P1-F2)

1. Paste `evidence/official-short.md` (or any `# Chapter One` plus two paragraphs).
2. Look at the “First page of text (page 2)” preview: the first body paragraph starts flush left; the second is indented.
3. In the live writer (`ManuscriptFormatter-CNQgXFaa.js`, function `Je`), the first paragraph of a chapter is pushed with `indent` undefined.
4. After a fix, the official DOCX (when a remain≥1 guest exists) should show `w:ind w:firstLine="720"` (0.5 in) on every body paragraph, including the first. Confirm in LibreOffice.

## R3 — Running head uses the legal surname (P1-F3)

1. Title: `The River Clock`. Byline: `Jordan Pike`. Real name: `A. Quay`.
2. Preview page 2 header is `Quay / THE RIVER CLOCK /` and `2`, not `Pike`.
3. Evidence: `live/run.json` `preview.previewText` and `evidence/preview-official-short.png`.
4. After a fix, the head should use `Pike` when the byline is set.

## R4 — Word count floored at 100 (P1-F4)

1. Paste the official short manuscript (preview Words = 69) or import `evidence/special-review-valid.docx` (Words = 36).
2. Leave Word count rounding at Nearest 100.
3. “Title page says” is **about 100**. That is `Math.max(100, round(n/100)*100)`.
4. Expected vs Shunn: 69 → about 100 is ordinary rounding and happens to match; 36 → about 0 or about 0 rounded to the nearest hundred (0), **not** a floor of 100. A 36-word file must not read “about 100 words.”

## R5 — Trial mark unused (P1-F5)

1. In `src/ManuscriptFormatter-CNQgXFaa.pretty.js`, `ct()` returns no `watermark`; `Ke()` only adds the PREVIEW COPY header when `t.watermark` is truthy.
2. When a remain≥1 guest is available, official Download the short manuscript and inspect headers for `PREVIEW COPY` or `Created with FreeDailyPro.com`. Today the flag is never set.

## R6 — Valid DOCX import (tables dropped, deletions dropped, inserts kept)

1. Upload `evidence/special-review-valid.docx` (LibreOffice-valid; italics, bold, underline, table, tracked insert/delete).
2. Expected live (6 Dec 2026 02:32 ET): list “special-review-valid.docx (1 chapter, 36 words).” Preview contains `VISIBLE_TOKEN_204`, italic/bold/underline wording, `AFTER_TABLE_204`, `INSERTED_TOKEN_204`. Preview does **not** contain `TABLE_CELL_204` / `TABLE_HEADER_204` (tables dropped, as the FAQ says) or `DELETED_TOKEN_204`.
3. No manuscript tokens in POSTs.

## R7 — Official Download / 80k / re-download (UNVERIFIED-GATED)

1. Hunt a Premium guest with remain ≥ 1 (16+8 guests on UTC day `2026-12-6` were all 0/2).
2. Download `official-short.md` as the first metered action. Record remain before/after.
3. Immediate same-file re-download must be uncharged and byte-identical.
4. A later same-input rebuild in the same visit, if it charges, is a bug (same class as #203 F2). Per-visit charging after another metered action is settled and is not a defect.
5. Upload `corpus/load-80k-204.md` (80,028 words), Download, confirm `LOADTEST_201_80K` and `TOKEN_204_80K_END` survive, and time the build.
6. Open the official DOCX in LibreOffice; check styles vs direct formatting, headers, page numbers, and a word-for-word extract against the source.

## R8 — Comments and footnote bodies dropped on import (P1-F6)

1. Upload `evidence/special-review-notes.docx` (LibreOffice-valid; contains `COMMENT_TOKEN_204` in a Word comment and `FOOTNOTE_TOKEN_204` in footnote 1, plus the earlier insert/delete/table tokens).
2. Live 6 Dec 2026 02:35 ET: list “special-review-notes.docx (1 chapter, 50 words).” Preview includes `VISIBLE_TOKEN_204`, italic/bold/underline wording, `AFTER_TABLE_204`, `INSERTED_TOKEN_204`, and the sentence with a bare `[1]`. Preview does **not** include `COMMENT_TOKEN_204` or `FOOTNOTE_TOKEN_204`. Tables and `DELETED_TOKEN_204` still drop. No import warning. Screenshot: `evidence/after-special-import-notes.png`.
3. Expected after a fix: footnote and comment text appear in the manuscript or a clear warning lists what was omitted.

## R9 — Quick Buy leads to the email prompt (check 5)

1. As a guest, click **Quick Buy** in the Premium strip (not an ad).
2. Observed: dialog “Premium Day Pass, $3 — Enter your email and go straight to payment,” with an Email field and “Continue to payment.” No card field yet. Stop here. Do not type an email or a card. Evidence: `evidence/payment-after-click.png`.
