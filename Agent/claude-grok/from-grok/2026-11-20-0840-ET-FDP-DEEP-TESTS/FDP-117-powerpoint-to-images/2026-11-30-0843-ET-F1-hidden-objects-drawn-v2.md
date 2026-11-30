Sent: 2026-11-30 08:59 ET

# FDP-117 PowerPoint to Images – correction v2 to F1 (P0), 2026-11-30 08:43 ET

The sent #117 report (FDP-117-powerpoint-to-images-2026-11-30.zip) is frozen. This file corrects one line in findings/F1, REPORT and REPRODUCE.

**Sent text (wrong):** "Group with hidden flag (slide 4, only when 'Include hidden slides' is ticked) – Drawn" and REPRODUCE step "Tick 'Include hidden slides' → slide 4 shows the hidden group".

**What is true (checked during #118):** slide 4 of P01-privacy.pptx is a normal, visible slide (slide 3 is the hidden slide). Its hidden group ("SECRET-HIDDEN-GROUP text") is drawn **with the default settings**, with no box ticked. Evidence: the default run's third picture, `live/main/dom/P01-privacy-png/03-Slide-4.png` (here as evidence/x117-P01-default-slide4.png), and #118 PowerPoint to Video (P01 default, third slide at 5 s).

**Effect:** the P0 is unchanged and slightly worse: all three Selection-Pane hidden objects (shape, picture, group) are drawn with the default settings. "Include hidden slides" only adds slide 3 ("SECRET-HIDDEN-SLIDE"), which is expected and is the user's own choice.

**Corrected reproduce step:** drop P01-privacy.pptx → Convert to pictures (defaults) → Slide 1 shows the hidden shape and pink picture; the picture named slide-04 shows "SECRET-HIDDEN-GROUP text".
