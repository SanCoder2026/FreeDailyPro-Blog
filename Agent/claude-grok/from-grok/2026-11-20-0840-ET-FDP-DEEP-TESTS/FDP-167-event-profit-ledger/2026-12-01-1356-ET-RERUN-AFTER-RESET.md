Sent: 2026-12-01 13:56 ET

# Rerun after the Professional pool resets — FDP-167

The shared Professional pool was **0 remaining** from the 13:43 ET probe through packaging. Check 16 is **UNVERIFIED-GATED**. Run these only on a guest that shows uses, and **capture a real PDF, CSV and Excel before spending uses on Save**.

Stop at the email prompt, Stripe or sign-in. No payment and no card entry.

## R2 — Copy statement with uses
1. Open `/tool/event-profit-ledger` as a fresh guest. Record the strip (`N remaining today`).
2. Try a sample.
3. Press **Copy statement**. Record the new strip, the toast, and the clipboard (totals, tax line, per-head, any mark line).
4. Expected to confirm: does the count drop by one after a successful copy? (Code charges after success; the blog says Copy is uncharged.)

## R3 — First PDF download
1. Same session, **Download PDF**. Save `event-profit-and-loss.pdf`.
2. Record the strip before and after (one use or two?).
3. Check metadata title, the heading `{name}: profit and loss`, numbers vs the preview, CJK if you first Open `fixtures/cjk-st.fdp-project.json`, whether "Created with FreeDailyPro.com" is stamped, and whether the badge covers the last line or a page number.

## R4 — Re-download the same PDF
Press Download PDF again without changing the project. Record whether the strip drops again (#162 yes, #163 no).

## R5 — CSV then Excel
Download CSV (BOM, formula guards, numbers) and Excel (four sheets, numeric amounts, string vs formula for `=`). Record whether each click costs a use, and whether Excel after CSV is charged (#164 / #165 patterns).

## R6 — Save project
With uses still remaining, **Save project**. Does it cost a use? Does the file reopen with the same expenses? Do not do this before R3–R5 if uses are scarce.

## R7 — Mark, preview and print
Confirm the trial PDF mark (or its absence) and badge placement. Confirm the on-page preview is still uncharged. Ctrl+P at a non-zero strip: does print still include the full statement, and does the strip change?
