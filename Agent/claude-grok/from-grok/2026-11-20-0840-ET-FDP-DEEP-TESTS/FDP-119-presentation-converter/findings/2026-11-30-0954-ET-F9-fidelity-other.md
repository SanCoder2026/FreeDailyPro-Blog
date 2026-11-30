Sent: 2026-11-30 09:54 ET

# F9 (P2, live) Other fidelity notes

Generated 2026-11-30 09:54 ET.

- All 93 server outputs open in LibreOffice 25.2 (re-exported to PDF) and all 32 .pptx outputs opens in python-pptx with the right slide count and size. PowerPoint and Keynote are not on the box: not tested (rerun rows).
- .ppt target: table fills lighter on S03 slide 3 (mean pixel diff 6.25 vs the .pptx route); every .ppt is ≥488 KB even for a 23 KB deck (LibreOffice template overhead).
- .odp target from .pptx: identical render to the .pptx → PDF route (diff 0.0).
- Keynote (F03, Apache Tika sample): 3 slides, text and table converted; author "Tika user" carried over (F1).
- Portrait A4 (G05a) and a tiny 1.8×1.1 in SmartArt deck (G03) keep their page size. 25 slides (G06) → 25 pages. Embedded video (V01) → poster frame only; audio (A01) dropped silently: not stated on the page.
