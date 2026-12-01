Sent: 2026-12-01 02:21 ET

# F8 · Duplication: merge or keep — 2026-12-01 02:20 ET

| tool | engine | overlap |
|---|---|---|
| Purchase Order Generator (#146) | same TradeDocumentTool | same form; differs in direction (buyer → supplier), Delivery date/terms, Ship to, "Authorised by", project bar |
| Packing Slip Generator | same TradeDocumentTool | no prices focus |
| Invoice Generator | separate | billing; no import from a quote; no link back |
| Receipt Maker | separate | after payment |
| Proposal Builder | separate (Premium) | narrative scope, timeline, priced lines, valid-for days, signature, Word + PDF |
| Freelancer Desk | Workflow Product | logs quotes and invoices |

**Reasoning:**
- A quote has distinct search intent ("quote", "quotation", "estimate") and a distinct place in the sale (before the invoice), so a separate page is justified.
- Today, though, it is the PO form with two labels changed. The differentiator should be what only a quote needs:
  1. a validity that follows the quote date, and an expired-quote warning;
  2. optional or alternative lines that aren't totalled;
  3. a deposit line (amount or %) shown under the total;
  4. a one-step "Create invoice from this quote" that carries parties and lines into Invoice Generator.
- Don't merge with PO (opposite direction, different readers).
- Proposal Builder and Quote should cross-link with one sentence each ("need a priced table → Quote; need a scope narrative → Proposal").
- **Verdict:** keep, and add 1–4 (questions for the owner).
