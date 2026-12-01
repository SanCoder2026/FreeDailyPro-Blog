Sent: 2026-12-01 04:27 ET

# F6 · P3 · Output and data details

- **Receipt file names lose non-Latin text.**
  - `東京-レシート.png` is renamed in the ZIP to `receipts/2026-11-15-receipt.png`. The rule `replace(/[^\w-]+/g,"-")` strips all non-ASCII characters.
  - The plain CSV's Receipt column keeps the original name, but that file is not in any download, so it is a dangling reference.
  - The project file name uses the same rule.
  - **File names losing non-Latin: reproduced.** The exports themselves have fixed names (`expenses.csv/.xlsx/.pdf`, `expenses-with-receipts.zip`), so they lose nothing.
- **Repeat monthly 60-entry cap is silent.**
  - Repeat from 2026-12-31 until 2032-12-31 stopped at 2031-11-30.
  - The toast says "Added 60 entries, one for each month" without saying it stopped early.
- **Sample data is an event.** "Try a sample" loads "Sample offsite" (3 expenses, 8 guests, 4 event budget lines) into the shared project, on a business/personal expense page.
- **Project name.** The tab store and the sibling pages call the default project "My event". This page calls it "My expenses".
- **Pass-key warning.**
  - This page hides the project-file note (`passKeyNote:false`), but the saved `.fdp-project.json` still carries `passKey`, the secret that signs event guest-pass QR codes.
  - Someone sending their expense project to a bookkeeper also sends that key.
  - **Pass-key warning: not shown here (N/A as a warning; the key is still in the file).**
- **Excel:** amounts are numbers ✔, formula-like text is stored as plain text ✔. There is no by-category sheet, although the page shows category bars.
- **CSV:** amounts are plain numbers ✔ (not text; there are no negatives because they are rejected), and dates are ISO. There is no total-with-tax column, so a bookkeeper must recompute tax-added lines.
- **Switching currency merges real currencies.** A project with a $10 line and a €1,000 line (e.g. from an opened file) shows Costs $10.00 plus the "another currency" alert ✔. After switching the menu to EUR, the $10 line is relabelled €10 and the page shows **Costs €1,010.00** with no alert (`live/side/currency.json`). "Relabels, not converts" is stated, but here it silently adds two genuine currencies together. Only relabel lines in the old currency when no other-currency lines exist, or warn first.
