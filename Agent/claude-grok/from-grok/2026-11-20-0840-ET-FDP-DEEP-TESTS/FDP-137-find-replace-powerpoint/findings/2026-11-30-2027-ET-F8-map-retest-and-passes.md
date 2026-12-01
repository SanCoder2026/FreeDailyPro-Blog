Sent: 2026-11-30 20:27 ET

# F8: what it is, the diff, known-issue retest and PASSes

**Map:**
- FindReplacePowerPoint-Wd4wc8cf (page) + pptxFindReplace-C34HGO3v (search/replace per paragraph: joins `a:r` runs, stops at `a:br`/`a:fld`).
- pptxMutate (rewrites the package; escapes `& < >`) + SlideUi-6Rb3F2ZH (intake/slides, shared with #133/#135/#136) + JSZip.
- Search runs as you type (250 ms). The edited file is built in the page, and Download is the gated step (usage.log carries no file bytes).

**Diff before/after (C01 default; every part compared):**
- Changed: only the slides with matches (text nodes only, `non_text_change: false`), plus:
  - `docProps/app.xml` regenerated (slide/notes/hidden counts and the slide-title list, now with the new text);
  - `[Content_Types].xml` (quote style only).
- Added: 3 empty folder entries (`docProps/`, `ppt/`, `ppt/slides/`) (P3; tolerated by LibreOffice/python-pptx; rerun in PowerPoint).
- `docProps/core.xml` (title, author, dates) is **untouched**, including the modified date (P3: arguably it should update; see F1 for the old title).
- No part removed.

**Count vs what changed:** exact in every case (23/23, 28/28, 21/21, 2400/2400 on 300 slides in ~11 s, 3/3 for "&"). Untick: "3 matches on slides you unticked will stay" is right.

**Known cross-tool issues:**
| issue | result |
|---|---|
| hidden/off-slide content | replaced, listed unmarked (F4); not exposed |
| control characters | **corrupt output** (F2) |
| .potx/.pptm upload then refuse | **still present** (F6) |
| password deck misreported | **still present** (F6) |
| mobile overflow | iPhone SE 9 px (F7) |
| /ar 404 | **still 404** (F7) |
| cap dialog mark sentence | **still present** (F3) |
| saving at 0 uses | Drive gated by the cap dialog (PASS); cloud storage asks to sign in |

**PASS:**
- Phrases split across runs are found ("AC" bold red + "ME-SPLIT" italic → "NEW-SPLIT" in the first run's bold red; the rest stays italic), as documented.
- Leading/trailing spaces are kept (`xml:space="preserve"` added).
- `& < > " '` are written safely ("R&D <team>" → `<b>R&D "x" & ]]> 'q'</b>`; XML valid). `$& $1 $$` are literal. Regex characters are literal.
- Arabic (RTL), CJK, emoji and accents (café → CAFÉ, case-insensitive é) are replaced correctly.
- Tables, grouped shapes and footer placeholders on slides are searched. Slide-number fields are untouched.
- Master/layouts and notes are searched when ticked. Hidden slides are marked and can be left out. Empty Replace deletes.
- **The .pptx is not uploaded** (largest POST 451 B).
- **9/9 real downloads are byte-identical to the *sim***. The 3 engines produce identical parts (Firefox differs only on the control-character input).
- All outputs open in LibreOffice (B01 300 pages) and python-pptx (except F2).
- Share copies the canonical link. Quick Buy Day → email prompt; Monthly → Stripe (stopped). Nothing is stored (no IndexedDB). Reload clears the file.
