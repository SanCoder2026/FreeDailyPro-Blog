Sent: 2026-12-01 05:33 ET

# Rerun after the pool resets (FDP-154) 2026-12-01 05:33 ET

The pool flickered at 05:26 and two real PDFs were made, so only these rows remain sim-only:

| # | row | why |
|---|---|---|
| R1 | Real Make with the S-nonlatin inputs | same bytes as sim-module expected (no mark on this tool) |
| R2 | Real Make with 200 rows and all 8 columns, portrait | confirm the 12-page and narrow-column results from sim |
| R3 | After any F1 fix: real Make with a long host line | the badge (x 449.6–598 pt, 14–34 pt from the bottom, measured in a real #153 Letter PDF) would sit over the footer line; `analysis/composite-footer-vs-badge.png` is a composite, not a real file |
