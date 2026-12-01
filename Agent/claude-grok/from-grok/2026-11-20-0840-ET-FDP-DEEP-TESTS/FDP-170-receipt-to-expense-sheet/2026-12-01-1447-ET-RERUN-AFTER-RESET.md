Sent: 2026-12-01 14:48 ET

# Rerun after the Professional pool resets — FDP-170

The shared Professional pool was **0 remaining** from the 14:25 ET probe through packaging, except a brief 10-use flicker at 14:28:51 ET that was gone before a file could be saved. Check 16 is **UNVERIFIED-GATED**. Run these only on a guest that shows uses, and **capture a real CSV before spending uses on Add to project or Save**.

Stop at the email prompt, Stripe or sign-in. No payment and no card entry.

## R2 — First CSV download

1. Open `/tool/receipt-to-expense-sheet` as a fresh guest. Record the strip (`N remaining today`).
2. Expand **Or paste the text of a receipt**. Add at least: Blue Door Cafe / 2026-10-16 / Total 17.53 / Sales Tax 1.03; a vendor `=HYPERLINK("http://evil.example","x")` / 2026-10-16 / Total 10.00; `東京 カフェ` / 2026-10-16 / Total 1200 (then fix the vendor if it became `Total 1200`); a refund Total -12.00.
3. Press **Download CSV**. Save `receipts-expenses.csv`.
4. Record the strip before and after (one use?). Check UTF-8 BOM, formula guard on the `=HYPERLINK` vendor and description, CJK as text, numeric amounts, tax included / tax rate, and that the refund is absent (current rule: total > 0).

## R3 — Re-download the same CSV

Press Download CSV again without changing the rows. Record whether the strip drops again (#162 yes, #163 no).

## R4 — Add to my project

1. Same session, press **Add N to my project**. Record the strip, the toast, and whether the added rows leave the sheet.
2. Open Expense Tracker, Event Budget Planner and Event Profit Ledger in this tab. Confirm the new expenses appear (vendor, date, amount, tax included) and that existing lines such as Harbour Hotel Venue $500 are **not** replaced (unlike #163 / #169 budget replace).
3. If the pool is tight, do this after R2–R3.

## R5 — Save project

With uses still remaining, **Save project**. Does it cost a use? Open the file on a fresh tab: un-added parse rows are expected to be **missing** (F3) unless a fix has shipped; expenses from a successful Add, guests and budget lines should still be there. Do not do this before R2–R3 if uses are scarce.

## R6 — OCR not charged

At a non-zero strip, queue a clean receipt and press **Read receipts**. Confirm the strip does not drop (code does not call `logUsageNow` here). Repeat for paste / Add as a row.

## R7 — Mark and print

This tool has no official PDF. Confirm whether the trial CSV carries any mark line. Confirm Ctrl+P at a non-zero strip still prints the sheet, and whether the strip changes. Sign-in-name mark exemption is N/A unless an official marked file appears.
