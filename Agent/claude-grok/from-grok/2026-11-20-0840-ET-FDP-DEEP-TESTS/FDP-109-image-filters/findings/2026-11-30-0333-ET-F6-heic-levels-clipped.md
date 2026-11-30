Sent: 2026-11-30 03:33 ET

# F6 (P2, carry-over of #108 F3): HEIC levels clipped
- H04-grey-ramp.heic (full-range nclx) → the output has 220 distinct levels; source 0–16 → 0 and 235–255 → 255.
- Same result in Chromium, Firefox and WebKit, with no filter (H04-none) and with Grayscale (H04-gray).
- Cause: the shared heic2any decoder ignores full_range_flag. iPhone HEIC photos edited here come out harsher before any filter is applied.
