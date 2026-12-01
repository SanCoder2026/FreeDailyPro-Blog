Sent: 2026-12-01 13:56 ET

# F4 — P2: Blog calls this Premium with 2 uses and says Copy is uncharged; all exports locked at 0; Ctrl+P bypass

**Severity: P2** for documentation and gating. Charging **with uses** is **UNVERIFIED-GATED**. Do not invent a per-click cost.

## What the code does
- Copy statement goes through `gateShare`: check the export gate, copy, then `charge()` after a **successful** copy (same pattern as #165).
- Download PDF, CSV and Excel each call unkeyed `logUsageNow` before building the file. An empty project (no income and no costs) is refused with a toast and should not charge. If the PDF/Excel builder throws after `logUsageNow`, a use may already have been counted (unverified).
- Save project is the shared project download (locked at 0 in this run).

## What was verified at 0 remaining
Copy, PDF, CSV, Excel and Save all opened the Professional cap dialog. No file landed. Clipboard after Copy was empty.

- Copy and Save: "Today's trial uses are done / Your input stays where it is, but downloading needs a pass." plus the 10-use / $4.99 / $1 / mark-on-PDFs-and-images sentence.
- PDF / CSV / Excel: "You've used today's trial uses" and the same 10-use / mark sentence.

This tool **does** have a PDF, so the mark sentence is in the right family. Whether a trial PDF is stamped, and whether the badge covers the last line or page number, needs a real file (R3, R7). Sim PDFs are unmarked.

The on-page preview, sample, Open, typo typing and break-even display ran at 0 and were not charged. **Ctrl+P at 0** printed the full statement (2 pages).

## Blog / FAQ vs behaviour
`/blog/build-event-profit-and-loss-statement` (the `/blog/event-profit-ledger` URL is 404):

- "Copying costs nothing. The PDF and CSV downloads are exports, and each one counts as one usage. Event Profit Ledger is a **Premium Application, which gets 2 trial uses a day** before a day pass or plan applies."

The live strip and cap dialog are **Professional, 10 trial uses a day**. Copy is gated at 0 and the code charges after a successful copy. Excel exists and is not mentioned. The blog's **worked dinner figures** for tax-exclusive vs tax-inclusive costs are consistent with `statementOps` (venue $6,500 at 8% → $7,020.00; tax on costs $1,237.04).

How-to / FAQ: "Copy it, or download a PDF or CSV" — omits Excel. Tax, per-head default, other currencies, and tab-only storage are accurate. Typo behaviour of the three number boxes (F1) is not mentioned.

## Suggested direction
Correct "Premium / 2 trial uses" and "Copying costs nothing" to match the Professional pool and the Copy gate (or change the gate to match the blog — Q4). Mention Excel. Decide whether Save should be available at 0. Treat Ctrl+P as a product decision (Q5).
