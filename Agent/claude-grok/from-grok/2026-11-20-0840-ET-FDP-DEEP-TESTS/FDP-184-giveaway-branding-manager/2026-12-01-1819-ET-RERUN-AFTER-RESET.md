Sent: 2026-12-01 18:20 ET

# Rerun after reset — FDP-184 Prize Draw & Event Merchandise Manager

Do these only when a guest context opens with Premium uses remaining. Capture a real Draw and `giveaway-draw.csv` before Save. Fill names (including a non-Latin name and a leading `=` cell) before the first Draw.

| ID | Action | Why |
|----|--------|-----|
| R1 | Official Draw on the sample guest list (and a CJK / Arabic / `=` line), then Download record (`giveaway-draw.csv`) | Draw and CSV each likely spend a use; confirm 2→1→0, BOM, formula `'` escape, SHA-256 vs an independent hash, UTC Date column after 19:00 EST |
| R2 | Official merch PDF and CSV after the sample 5-head totals | Charging, mark, CJK as text vs image, title |
| R3 | Official certificates PDF or ZIP (5 confirmed) | Mark, fonts, `{event}` / `{date}`, title |
| R4 | Official labels PDF and Test page | Whether Test page spends a use; declined guests excluded |
| R5 | Copy (draw record and merch order) while remaining > 0 | Official blog says copying is not metered; both were capped at 0 |
| R6 | Add total to my budget while remaining > 0 | Capped toast on this run; #169 had it uncharged — confirm |
| R7 | Draw again on the same name | Confirm a second use, discarded-draw line in the new record, and whether the user can keep re-drawing |
| R8 | Save project while remaining > 0 | Locked at 0; confirm the file still has no merch rows or draw record |
| R9 | Winner-count typo on a real Draw (`4.200`, `1e9`, `0`) | Parser is live in the field; not used in a draw on this run |
| R10 | Thousands of entries; unit-cost typo with People restored | Performance; cost typo was contaminated by People=0 on this run |

Earlier open reruns from #178–#183 stay in those zips. This file is only #184.
