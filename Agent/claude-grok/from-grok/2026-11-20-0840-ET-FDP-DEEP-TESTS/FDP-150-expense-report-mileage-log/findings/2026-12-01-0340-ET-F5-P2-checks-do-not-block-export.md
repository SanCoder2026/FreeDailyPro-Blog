Sent: 2026-12-01 03:41 ET

# F5 · P2 · Warnings show but exports go ahead; negatives are accepted

**Evidence:** EDGE (sim): page issues list, PDF `live/sim-EDGE/blobs`, CSV.

**The page lists these:**
- "Expense 1: add an amount" (−20) and "Expense 2: add an amount" ("abc");
- "Trip 1: add the miles…" (−10);
- "Trip 2: the end odometer is below the start";
- "Trip 5: add a date".

**Yet** `getDoc` only refuses when there are no lines at all, so the PDF and both CSVs are built.

**Effects:**
- **−$20.00 is printed and subtracted**: Total expenses and the reimbursement are reduced.
- The Expenses CSV writes it as `'-20.00` (text), so a spreadsheet SUM skips it. This is the #149 F1 pattern.
- **Advance −50:** the summary prints "Less advance received **$50.00**" while the net becomes gross **+ $50**.
- An undated trip prints with no date at the 2025 rate (70¢).
- An amount of 99,999,999,999 is accepted (and wraps in the PDF, F6).

**Fix:**
- disable the downloads while the issues list is not empty, or ask once;
- reject a negative advance;
- treat a refund as its own line type if needed.
