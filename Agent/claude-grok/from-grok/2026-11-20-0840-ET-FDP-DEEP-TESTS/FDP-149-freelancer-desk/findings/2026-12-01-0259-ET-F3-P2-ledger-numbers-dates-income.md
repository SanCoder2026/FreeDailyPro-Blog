Sent: 2026-12-01 03:00 ET

# F3 · P2 · Ledger amounts, repeat dates, "today" and income

**Evidence:**
- code: `FreelancerDesk-D2qrK1PO.js`;
- sim-module: the site's `money-D0LlgBmD.js` run in Node. Results are in `evidence/results/sim/sim-module-helpers.json`.

**1. Amount parsing.** The Amount box and the "Record payment" prompt use `d()`, which strips only `$`, commas and spaces:
- "1.234,56" → 1.23; "1,5" → 15.00;
- "€50" → 0; "50 EUR" → 0; "٣٠٠" → 0; "1e3" → 1000.00.
- No message is shown. This is the same family as the #146/#147/#148 European-number finding.

**2. Monthly repeats drift.**
- `cs()` builds each draft from the previous draft's date with a month-end clamp. A retainer billed on the 31st goes 2026-02-28 → 03-28 → 04-28 → 05-28 and stays on the 28th.
- Quarterly from Mar 31: 06-30 → 09-30 → 12-30.
- Fix: keep the series' anchor day and clamp from it each time.

**3. "Today" is the UTC date.**
- `t()` = `new Date().toISOString().slice(0,10)`: 19:30 ET on Dec 1 gives "2026-12-02".
- This affects the default sent and payment dates, the overdue list, "N days late" and the statement's "as of" date.

**4. Receipts never count as income.**
- `Ce()` builds "Income received" only from payments on invoice entries.
- A receipt entry (for example cash with no invoice) has no Record payment button and adds nothing to income or the year-end CSV.
- The page says the year-end CSV holds "income received".

**5. Overpayment.** A payment above the balance is accepted and marks the invoice paid, with no note of the overpayment.

**Not reproduced:**
- negative amounts are clamped to 0;
- money is held in integer cents, so there is no rounding drift.
