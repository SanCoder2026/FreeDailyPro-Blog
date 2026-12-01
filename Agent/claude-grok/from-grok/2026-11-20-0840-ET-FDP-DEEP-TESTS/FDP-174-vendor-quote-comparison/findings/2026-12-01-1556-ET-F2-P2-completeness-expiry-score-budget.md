Sent: 2026-12-01 15:57 ET

# F2 — Completeness, UTC expiry, score inflation, Add to budget, import headers (P2)

**What the tool is good at:** grouping quotes by item, cheapest-first ranking, spread, expiry badges, Accept (closes the others), Add to budget, optional weighted score, CSV and Copy, writing the accepted amount into Event `data.budgets`.

**Gaps vs a full procurement comparison:** no line items or scope checklist, no tax/fees/discount/deposit amount or balance due, no per-head cost, no payment schedule, cancellation is a three-way enum only, no attachments, no decision log, no PO or delivery slip on this URL (those live on Event Vendor Quote Manager). FAQ "When not to use it: It compares price only" undersells the optional weighted score, and Limitations do not mention it.

**UTC expiry.** `L()` is `new Date().toISOString().slice(0, 10)`. A quote valid until 2026-12-01 is still live at 15:48 ET (UTC still 1 Dec) and is **Expired** when the clock is 2026-12-02 01:00 UTC (20:00 ET on 1 Dec): "No live quotes." After 19:00 ET, a quote whose valid-until date is "today" in America/New_York drops out of the ranking. The project's time zone is not used.

**Sample.** On 1 Dec 2026 the sample "Lunch and dinner, 8 guests" quotes (valid until 2026-10-31) are both Expired, so the group has no live quotes and no cheapest. Accept is still offered on expired rows; Add to budget is blocked after accept, as the FAQ says.

**Weighted score.** Missing criteria are omitted from that quote's average. On the rich set the formula-named $4,000 quote scored **95/100 (1 of 4 points)** and outscored the cheapest $3,800 quote at 85/100 (4 of 4). There is no "recommended" badge from the score, but the number is easy to misread as a winner.

**Add to budget** is uncharged, writes `planned: 3800` and `notes: "Quote from 東京弁当"`, and refuses a second line ("There is already a budget line for Catering") instead of replacing. The line carries to Event Budget Planner, Event Profit Ledger, Event Closure Report Maker and Event Vendor Quote Manager in the same tab.

**Import Nom.** `Fournisseur;Service;Prix;Statut` → "The file is missing the required columns: Vendor, Amount." Semicolon detection exists in `csvParse`, but those headers are not aliases. A 60-quote / 8-group file opened without a freeze (3 s settle).
