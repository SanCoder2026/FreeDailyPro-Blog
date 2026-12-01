Sent: 2026-12-01 17:06 ET

# F4 — P2: charging (partly verified) and the guides

## Live charging (guest, America/New_York)

- Sample uncharged (context A, 16:58–16:59 ET, 2→2).
- Profit PDF 2→1, one `usage.log` (`toolId: profit-expense-manager`). No double count.
- Budget Excel 1→0, one `usage.log`.
- Copy statement at 0 remained 0 (unknown guest).
- Blank CSV at 0 remained 0 and **did download** a header-only template.
- Save project and Download budget and expenses CSV at 0: cap “Today's trial uses are done”, 2 Premium uses, **$9.99 / $3**, mark-removal sentence, no file.
- Quick Buy: Day Pass $3 email prompt; stopped; no card.
- 0 guest-name markers in POST/PUT bodies.

UNVERIFIED-GATED: merch PDF/CSV, income exports, timesheet PDF, profit CSV/Excel, official budget CSV, re-download, Save when uses remain, known-user Copy.

## Blogs and FAQ

Linked official guides that return 200:

- `/blog/manage-event-budget-receipts-and-profit` — correctly calls this a Premium Application with 2 trial uses a day and says each export is one use. It mentions Save as the way to keep the file; it does not say whether Save is metered.
- `/blog/capture-event-receipts-against-budget` — describes receipts against budget and “2 trial usages.”

Also 200, not the primary slug: `/blog/build-event-profit-and-loss-statement` still says **Event Profit Ledger is a Premium Application with 2 trial uses** and “Copying costs nothing.” That is the #167 wording bug (Ledger is Professional, 10 uses). `/blog/event-budget-planner` is a $4,500 community-dinner worked example.

404: `/blog/profit-expense-manager`, `/blog/event-profit-expense-manager`, `/blog/event-profit-ledger`, `/blog/receipt-to-expense-sheet`, `/blog/event-merchandise-order`, `/blog/event-timesheets`.

FAQ is accurate on shared steps, sample, tab storage, break-even, pledged vs received, “not tax advice,” and “each export counts one usage.” It does not mention that Save is an export or that Blank CSV is not metered.

Suggested direction: document Save as an export if it is one. Fix or drop 404 slugs. Correct the Profit Ledger blog that still calls that Professional tool a Premium app with 2 uses. Do not use the word “free” in new copy.
