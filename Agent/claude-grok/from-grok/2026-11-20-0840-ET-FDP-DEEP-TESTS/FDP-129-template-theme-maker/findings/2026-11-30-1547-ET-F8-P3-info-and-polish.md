Sent: 2026-11-30 15:47 ET

# F8 (P3): wording and polish

Generated 2026-11-30 15:47 ET.

- **The fixed-settings note shows twice**, worded differently:
  - "1 colour and 0 font settings in the slides, layouts and masters are fixed in the file and will not follow the new theme."
  - then "1 colour and 0 font settings are written directly into slides, layouts or the master…".
  - With many: "77 colours and 59 font settings…" and then "**77 colour** and 59 font settings…" (no plural). Keep one line, with plurals.
- **"11 colours changed" after all 12 were typed** (A02). Background (light 1) was typed as FFFFFF, its current value, so it is skipped silently and stays a system colour (sysClr window). That is right, but say "11 changed, 1 already that colour".
- **Clearing a font field** (A16 "" / "   ") silently keeps the old font. Say so, or restore the value on blur.
- **The checkbox label "…from the kept slides"** is wrong for authors (F1), and the box should be disabled or relabelled for "None".
- **The theme name is also written to the colour and font scheme names** (clrScheme/fontScheme = "Contoso 2027"). That is fine, but PowerPoint shows them in Design → Variants → Colors/Fonts, so say it.
- **Multi-master (B01).** "One Name" is written to both themes, so PowerPoint will list two themes with the same name. Suffix the second ("One Name 2").
- **Folder entries.** The output zip carries folder entries (ppt/, ppt/theme/, docProps/), the same as other PowerPoint tools. Harmless for PowerPoint and LibreOffice, but non-standard for OPC; drop them.
- **"None (layouts only)" preview.** The After panel still showed "Drawing slide…" with "Slide 1 of 0" when captured, about 3 s after the result line (live/main/shots/A05). Show the layouts instead ("11 layouts") so people see what they get.
- **Disclosure.** "This template was checked in LibreOffice. It has not been tried in desktop PowerPoint." is honest. Keep it until a PowerPoint check is done (rerun row).
- **Privacy text.** It lists ".ppt, .pps, .pot, .odp, .otp, .key and similar" as uploaded. .potx and .pptm are uploaded too (F5); name them, or stop uploading them.
