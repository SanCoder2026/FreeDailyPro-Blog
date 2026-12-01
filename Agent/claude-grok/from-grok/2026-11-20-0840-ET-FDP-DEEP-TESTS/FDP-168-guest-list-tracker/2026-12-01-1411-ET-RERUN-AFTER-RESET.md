Sent: 2026-12-01 14:12 ET

# Rerun after the Professional pool resets — FDP-168

The shared Professional pool was **0 remaining** at the first probe and again at packaging. A mid-run DOM session briefly showed 10 remaining; that session did not click an official download. Check 16 is **UNVERIFIED-GATED**. Run these only on a guest that shows uses, and **capture a real CSV and Excel before spending uses on Save**.

Stop at the email prompt, Stripe or sign-in. No payment and no card entry.

## R2 — First CSV download

1. Open `/tool/guest-list-tracker` as a fresh guest. Record the strip (`N remaining today`).
2. Open `fixtures/charge-export.fdp-project.json` (or the rich fixture if that file is not there): CJK name, formula-looking name, Arabic invited guest, known headcount (People coming should be 8: Maya 2 + 東京 佐藤 2 + formula 1 + Lukas attended 3).
3. Press **Download CSV**. Save `guest-list.csv`.
4. Record the strip before and after (one use?).
5. Check UTF-8 BOM, quoting, formula injection guards on `=HYPERLINK`, `+`, `-`, `@`, CJK and Arabic text, plus-ones stored as numbers or plain digits, and the file name.

## R3 — Re-download the same CSV

Press Download CSV again without changing the project. Record whether the strip drops again (#162 yes, #163 no).

## R4 — Excel

Press **Download Excel**. Save `guest-list.xlsx`. Record whether the click costs a use. Check sheet "Guest List", a People coming column, numeric totals, formula cells stored as text (no formula tags), CJK, and whether totals match the tiles (Total guests 6, Confirmed 3, Invited 1, Declined 1, Attended 1, People coming 8, Need a room 1, dietary 3, access 1 — confirm against the fixture you opened).

## R5 — Get a blank CSV

Press **Get a blank CSV**. The click handler does not call `logUsageNow` and does not mark the download as unmetered. At 0 it is locked. With uses: does a file named `guest-list-template.csv` download, and does the strip change?

## R6 — Save project

With uses still remaining, **Save project**. Does it cost a use? Does the file reopen with the same guests and the pass-key warning still accurate? Do not do this before R2–R4 if uses are scarce.

## R7 — Mark, print and double count

This tool has no official PDF, so there is no trial PDF mark or sign-in-name exemption to confirm. Confirm Ctrl+P still prints the list and does not change the strip. Confirm Import and Open still do not change the strip. If a single click ever drops the strip by two, record it.
