Sent: 2026-12-01 14:24 ET

# Rerun after the Professional pool resets — FDP-169

The shared Professional pool was **0 remaining** from the 14:13 ET probe through packaging. Check 16 is **UNVERIFIED-GATED**. Run these only on a guest that shows uses, and **capture a real PDF and CSV before spending uses on Save or on extra Copy clicks**.

Stop at the email prompt, Stripe or sign-in. No payment and no card entry.

## R2 — Copy order with uses

1. Open `/tool/merchandise-order-sheet` as a fresh guest. Record the strip (`N remaining today`).
2. Leave the defaults, or Open `fixtures/rich.fdp-project.json` (3 heads, $282.00).
3. Press **Copy order**. Record the new strip, the toast, and the clipboard (item lines, sizes, total, any mark line).
4. Expected to confirm: does the count drop by one after a successful copy? (Code uses `gateShare`.)

## R3 — First PDF download

1. Same session, **Download PDF**. Save `merchandise-order.pdf`.
2. Record the strip before and after (one use or two?).
3. Check metadata title, heading `{name}: merchandise order`, totals vs the tiles, CJK if you first rename an item (note: merch names are not in the project file, so do this in the same tab), whether "Created with FreeDailyPro.com" is stamped, and whether a badge covers the footer, the total or a page number.

## R4 — Re-download the same PDF

Press Download PDF again without changing the sheet. Record whether the strip drops again (#162 yes, #163 no).

## R5 — CSV

Press **Download CSV**. Save `merchandise-order.csv`. Record whether the click costs a use. Check BOM, formula guards, numeric unit and line costs, and CJK/Arabic as text.

## R6 — Save project

With uses still remaining, **Save project**. Does it cost a use? Open the file on a fresh tab: merch rows are expected to be **missing** (F2) unless a fix has shipped; guests and the Merchandise budget line should still be there. Do not do this before R3–R5 if uses are scarce.

## R7 — Mark, budget button and print

Confirm the trial PDF mark (or its absence) and badge placement, and the sign-in-name exemption if a signed-in name is available. Confirm Add total to my budget still does not change the strip. Ctrl+P at a non-zero strip: does print still include the full order, and does the strip change?
