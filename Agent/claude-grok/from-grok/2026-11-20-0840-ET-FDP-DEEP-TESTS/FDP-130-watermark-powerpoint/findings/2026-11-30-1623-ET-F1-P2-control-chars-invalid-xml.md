Sent: 2026-11-30 16:24 ET

# F1 (P2): a control character in the watermark text breaks every slide's XML

Generated 2026-11-30 16:23 ET. *sim* outputs (the Blob the page builds; the trial pool was 0, so Download was gated).

## What happens
- Text that holds a vertical tab (U+000B, what Word and PowerPoint put in a title typed with Shift+Enter) or U+0001 is accepted with no message. Typing it (A13) and pasting it with Ctrl+V (X01, value "DRAFT\u000bCOPY") behave the same.
- The character is written raw into `<a:t>` on every watermarked slide: 7 of 7 slide parts fail with "PCDATA invalid Char value 11".
- **python-pptx:** refuses the file (XMLSyntaxError).
- **LibreOffice:** opens it, but the watermark is gone from every slide (analysis/text-aspect-remove.png, row A13). The user gets an unmarked deck and is told it is marked.
- **Desktop PowerPoint:** not available here; a repair prompt or a refused file is likely (rerun row).
- Same bytes on Chromium, Firefox, WebKit and phone emulation for the other cases (engines-identical.txt); A13 is Chromium.

## Why
pptxMutate escapes only & < > (now/js/pptxMutate…pretty.js line 15). The validator checks length 1–80 and nothing else. Presentation Finisher calls the same pptxWatermark function with its own 80-character text field, so it is very likely affected too (not run live).

## Why it matters
Text copied from a slide title or a Word heading is the most common source of a watermark line ("CONFIDENTIAL<Shift+Enter>Board only"). The preview looks fine, the user pays, and the deck either needs repair or silently loses the mark.

## Fix
- Strip XML-illegal characters (U+0000–U+0008, U+000B, U+000C, U+000E–U+001F, U+FFFE/FFFF, lone surrogates) before writing; turn U+000B/line breaks into `<a:br/>` if two lines are wanted.
- Do it in the shared writer so Finisher is covered.
- Retest: test-cases T1.

Severity: P2 (broken or silently unmarked output from a plausible paste; no data leak). Same class as #129 F3.
