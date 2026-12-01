Sent: 2026-12-01 05:09 ET

# Rerun after the pool resets (FDP-153) 2026-12-01 05:08 ET

| # | row | why |
|---|---|---|
| R1 | Fresh guest with uses left: click Test page only; read the strip and `usage.log` | confirm the Test page costs a use (code: download helper without the no-charge flag) |
| R2 | Make labels PDF twice in a row with uses left; count `usage.log` calls and the strip | confirm one use per click (one log seen at 04:51, pool already full) |
| R3 | Save project with uses left; open the JSON | confirm it has no label text |
| R4 | Custom grid with 0 mm bottom margin, rows filling the page; real Make labels PDF | see whether the mark badge prints on the last labels |
| R5 | Real PDFs for the S-T and S-B cases | same bytes as sim-module plus the badge |
