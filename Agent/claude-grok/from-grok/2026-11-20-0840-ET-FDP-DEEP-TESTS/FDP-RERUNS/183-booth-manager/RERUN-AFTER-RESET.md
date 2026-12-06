Sent: 2026-12-05 23:46 ET

# Rerun after reset — FDP-183 Event Booth Manager

Do these only when a guest context opens with Premium uses remaining. Fill the floor **before** spending a use on an empty plan. Do not spend the first use on Save.

| ID | Action | Why |
|----|--------|-----|
| R1 | After sample, click Fill rows, then official floor PDF (`bl-pdf`) | Official floor PDF timed out on an empty canvas; remain stayed at 2 |
| R2 | Official floor PNG (`bl-png`) and floor CSV (`bl-csv`) | Not captured; charging and mark / scale on the real file |
| R3 | Official lead-sheets PDF (`lp-make`) and lead CSV (`lc-csv`) | Not captured; confirm blank-sheet vs filled, UTF-8 BOM, mark |
| R4 | Re-export exhibitors CSV after importing a formula company (`=SUM(1,2)` or quoted `=HYPERLINK`) | Confirm the shared exporter prepends `'` on the official file |
| R5 | Blank CSV and Copy summary while remaining > 0 | Both capped at 0; confirm whether they spend a use |
| R6 | Save project while remaining > 0 | Locked at 0; confirm whether the file contains floor items or leads (schema on the sample JSON has neither) |
| R7 | Per-click / preview charging on floor and badges | Preview and Fill rows were uncharged; official per-file for remaining formats UNVERIFIED-GATED |
| R8 | Form fee typo (`1e9`, `4.200`, `10-20`, `49,99`) via a real Add exhibitor save | Scripted Add did not keep a form row; import path was the live proof |
| R9 | Hundreds of booths (Fill how-many 200+) | Performance, pagination, split pages, drag and touch; only 20 were placed |
| R10 | Scale: measure official floor PDF / PNG against entered 30 × 20 m and 3 × 3 m booths | Visual canvas looks proportional; official drawing not captured |

Earlier open reruns from #178–#182 (other tools) stay in those zips and in `/workspace/deep/SIGNIN-NEEDED.md`. This file is only #183.

## Status update — 5 December 2026, v2

Sent: 2026-12-05 23:45 ET. This update does not edit the sent #183 zip. See `docs/RERUN-v2-2026-12-05.md`.

A Premium guest opened at 2 remaining. R1 official floor PDF, R2 official floor PNG, and R10 scale measurement are verified. Fill rows was uncharged. The official 30 × 20 m hall and 3 × 3 m booths measure at a uniform 23.5 pt/m (PDF) and 53.333 px/m (PNG). Back-to-back row starts are 1 / 4 / 10 / 13 m, last row ends at 16 m, matching the official blog example. **P1 scale candidate cleared** for this case. Paper is Letter, not A4. R3–R9 remain open. Floor CSV was not taken (both uses went to the PDF and PNG).
