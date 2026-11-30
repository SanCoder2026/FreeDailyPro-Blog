Sent: 2026-11-30 10:40 ET

# F1 (P2): numbers typed as plain text get a second number, and there is no way to restyle existing numbers

Generated 2026-11-30 10:40 ET · evidence: results/main A6-N04-existing-default, R1-N04-remove; results/extra A10-A1out-readd-slideN; analysis/render-crops.png; analysis/inspect-main.json.

## Intent
Someone fixing an inherited deck wants exactly one number on every slide, in one consistent style.

## What happens
The tool only recognises numbers that are real slide-number placeholders (`p:ph type="sldNum"`).

- **N04 slides 2 and 3** already have real fields (green, 14 pt). They are left alone, as promised. The result is two styles in one deck: green 14 pt on slides 2–3 and grey 12 pt everywhere else.
- **N04 slide 4** has a plain "4" text box and gets a second "4". LibreOffice renders it as "4   4".
- **N04 slide 5** has "Page 5 of 8" and also gets "5". LibreOffice renders it as "Page 5 of 8   5".
- **Remove** takes off only the real fields; the typed numbers on slides 4 and 5 stay. This is disclosed only for numbers on the master or layouts.
- **Changing the style of an already-numbered deck** (the tool's own output re-dropped with "Slide 3" / Bottom left) gives "Every slide already has a slide number, so nothing was added." To change the style the user has to remove, download (1 use), drop the file again, add, and download again (another use).
- **FAQ:** "What if a slide already has a number? It is left as it is." That is true only for real fields.

## Outcome wanted
1. Spot number-like text boxes near the corners (a bare digit, "Page N", "N / M") and warn about them on those slides. Optionally offer to replace them.
2. Add a third mode, "Replace existing numbers", that removes and adds in one pass, so the whole deck gets the chosen style.
3. Make the FAQ wording precise: "a slide that already has a PowerPoint slide-number field…".
