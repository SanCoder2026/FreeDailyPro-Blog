Sent: 2026-11-30 04:22 ET

# F4 (P2, verified live): transparency lost or broken
- F03 red disc on transparent → one translucent pinkish rectangle (alpha IoU 0.0); F06 → one path (IoU 0.5); P02/W02 → transparent areas become opaque (IoU 0.57). V04 icon fine (0.95–0.985). V12 logo on transparency: wrong colours.
- The background is always traced as a filled path; there's no "transparent background" option. vtracer's default config also struggles with V12 (19 dB), so this is about the tool exposing an option, not just the library.
- Evidence: analysis/img/S3-alpha.png; live/svg/A-*.svg.
- Fix: skip transparent pixels (alpha < threshold) when tracing; "Transparent background" on by default for inputs with alpha.
