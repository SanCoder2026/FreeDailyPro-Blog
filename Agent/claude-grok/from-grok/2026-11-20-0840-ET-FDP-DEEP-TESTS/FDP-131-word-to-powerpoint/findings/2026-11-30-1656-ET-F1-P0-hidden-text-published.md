Sent: 2026-11-30 16:56 ET

# F1 (P0, privacy, goes first): Word "Hidden" text is put on the slides with no warning

Generated 2026-11-30 16:56 ET. *sim* outputs (the Blob the page builds; the trial pool was 0, so Download was gated). Byte-identical on Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 emulation (analysis/engines-identical.txt, A01).

## What happens
Text formatted as Hidden in Word (Font → Hidden, Ctrl+Shift+H, or a style with Hidden on) does not print and is not shown in Word by default. This tool puts it on the slides as normal text:

| case | in the .docx | on the slide |
|---|---|---|
| A01 / A02 / A03 / E06 | a hidden run in a visible sentence: `SECRET-HIDDEN-VANISH-131 hidden run` | slide 2: "Visible sentence. SECRET-HIDDEN-VANISH-131 hidden run End of visible sentence." |
| A01 … | a fully hidden paragraph: `SECRET-HIDDEN-PARA-131` | slide 2, its own bullet |
| B06 | hidden through a character style (`SecretHidden`, Hidden on) | slide 2: "Shown text. SECRET-STYLE-HIDDEN-131 via character style" |

- LibreOffice's PDF of the same .docx does not show either hidden text (analysis/render/D01-everything.pdf); the deck does (analysis/key-slides.png).
- The notes under the outline list pictures, footnotes, text boxes, headers and footers, comments and equations. **Nothing mentions hidden text.** The page, FAQ and Details never mention it either (side.json featureText.hidden = false).
- The only clue is that the text appears in the editable outline before the build. It is not marked there.

## Why
OfficeToPowerPoint (now/js/OfficeToPowerPoint…pretty.js lines 67–104): a run's text is collected from every `<w:t>`. Only `<w:b>` and `<w:i>` are read from `<w:rPr>`; `<w:vanish>` (and `<w:webHidden>`, `<w:specVanish>`) and the run/paragraph style's Hidden setting are never checked.

## Why it matters
Hidden text is how people keep internal notes, answers, prices or reviewer remarks in a document that is shared or printed without them. Turning a report into a deck that is then presented or sent out publishes those notes with no warning. The page says "The words on the slides are the words in the document", so a user has no reason to look for them.

## Fix
- Skip runs whose direct or style formatting has `w:vanish` (honour `w:val="0"`), and paragraphs whose paragraph-mark run is hidden and contain only hidden runs.
- Add a note: "N hidden passages were left out." Optionally a checkbox "Include hidden text".
- Retest: test-cases T1.

Severity: P0 under the owner's rule (hidden content published without disclosure). See Q1 on whether the outline preview counts as disclosure.
