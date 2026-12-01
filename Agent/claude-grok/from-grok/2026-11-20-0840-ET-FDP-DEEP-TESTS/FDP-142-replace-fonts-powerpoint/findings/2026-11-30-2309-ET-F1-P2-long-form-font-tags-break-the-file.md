Sent: 2026-11-30 23:10 ET

# F1 (P2, P1 if such decks are common): a font element in long form gives a broken file

Generated 2026-11-30 23:09 ET. Evidence: evidence/results/A/blobs/R1.s0.sim.pptx, R1b.s4/s5.sim.pptx, W4.s0.sim.pptx; evidence/analysis/ana-A.json; evidence/results/A/case-R1b.jpg; engine code evidence/page/js/pptxFonts.pretty.js.

## What happens
- Input slide1.xml (valid): `<a:rPr lang="en-US"><a:latin typeface="OpenTag Font"></a:latin></a:rPr>`.
- The engine matches only the opening tag (`/<a:(latin|ea|cs)\b([^>]*?)\btypeface="([^"]*)"([^>]*?)(\/>|>)/`) and always writes a self-closing element.
- Output: `<a:rPr lang="en-US"><a:latin typeface="Arial"/></a:latin></a:rPr>` → "Opening and ending tag mismatch: rPr … and latin".
- The page shows "17 fonts replaced in 21 places. 1 embedded font copy removed." and enables Download. The After preview is blank (screenshot case-R1b).
- python-pptx: "Opening and ending tag mismatch". LibreOffice opens it (lenient parser). Desktop PowerPoint was not available; a parse error in a slide part normally makes it offer a repair.
- Any replacement of that font breaks the file: "Use one font for everything" (R1, W4) and the single row OpenTag Font → Tahoma (R1b step 4, then every later step).

## Why P2 and not P1
PowerPoint writes these elements in the short form, so the trigger is decks from other generators or hand-edited XML. The result is a silently broken file that the user is charged for (F5). Raise to P1 if support sees such decks.

## Fix (direction)
Match the whole element, including an optional `</a:latin>` closing tag, or edit with an XML parser. Parse every changed part before offering Download, and show an error instead of a broken file.
