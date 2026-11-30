Sent: 2026-11-30 08:19 ET

# F6 (P2) Inputs and error messages

Generated 2026-11-30 08:19 ET.

| Input | Result |
|---|---|
| .pptx (S03, G01–G08, P01, R01) | Converted |
| .ppt (F01), .odp (F02), .key (F03) | Converted; the intake says these are uploaded for conversion (disclosed). Fine, but the Tip text still says "convert .ppt in PowerPoint first", which contradicts the intake |
| Empty 0-byte file (C01) | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." OK |
| Truncated zip (C02) | Same message. OK |
| Text renamed to .pptx (C03) | Same message. OK |
| Password-protected deck (C04) | Same "damaged" message. Should say "This presentation is password-protected; open it in PowerPoint, remove the password and save a copy" |
| Deck with a dead linked picture (X01) | Whole conversion fails, "Make sure it is a valid .pptx" (F4) |
| 87 MB, 60 slides (B02/B03) | Converted (18 s / 51 s). No progress per slide beyond "Opening the presentation…" |
