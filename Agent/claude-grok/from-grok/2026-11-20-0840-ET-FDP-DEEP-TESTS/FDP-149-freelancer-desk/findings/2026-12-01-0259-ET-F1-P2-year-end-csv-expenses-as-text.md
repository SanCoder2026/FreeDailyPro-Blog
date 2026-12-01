Sent: 2026-12-01 03:00 ET

# F1 · P2 · Year-end CSV writes expense amounts and totals as text

**Evidence:** sim-module. `scripts/sim149-yearend.mjs` runs the Desk's `ms()` row building with the site's own `csv-DBvSFDe9.js` and `money-D0LlgBmD.js`. Output: `evidence/results/sim/sim-module-year-end-2026.csv`.

```
Expense,2026-03-02,,Adobe CC,Software,,'-59.99
Expense,2026-08-14,Acme Corp,"'=HYPERLINK(...)",Travel,,'-120.50
Total expenses,,,,,,'-180.49
```

**Why it happens:**
- `ms()` writes expenses as `N(-amountCents)`, a string like "-59.99".
- The shared CSV escaper treats a leading "-" as a formula start and prefixes `'`.
- In a CSV opened in Excel, Numbers or Sheets, the apostrophe is kept as visible text and the cell is text. SUM and pivot tables skip it.

**Impact:**
- The file is sold as "Year-end CSV for your accountant".
- Every expense row and the Total expenses row are non-numeric. A negative "Income minus expenses" would be too.
- Income, mileage and still-owed rows are positive, so they stay numeric. The breakage is uneven and easy to miss.

**Fix:** either of these:
- write expense amounts as positive numbers, since the Section column already says "Expense";
- let the escaper pass plain numbers unchanged (`/^-?\d+(\.\d+)?$/`) while still prefixing real formulas.

Check the ledger CSV too: Amount, Paid and Outstanding are ≥ 0 today, so they are not affected.

**Live check:** unverified, gated (SIGNIN-NEEDED row 9).
