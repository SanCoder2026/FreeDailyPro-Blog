Sent: 2026-11-30 07:53 ET

# F5 (P1): "Include speaker notes" and "Include hidden slides" carry over to the next file

- **Fix run, one page:**
  - K02: P01 with notes and hidden slides ticked.
  - Choose a different file → K03 (G04, nothing touched): `ph-notes=true`, `ph-hidden=true`, and the output has 5 slides, including the hidden one.
  - K04 (X01, nothing touched): notes are included (`speaker notes included`).
  - After a page reload (K07), both are off, and the status says "1 hidden slide left out".
- The FAQ promises "Only if you tick the box, so notes are not shared by accident."
- The state lives in the React component (`c` and `f` useState) and "Choose a different file" only clears the file.
- In the main run this also caused H01, P04 and P05 to include the hidden slide: settings came from the previous case.
