Sent: 2026-12-01 11:05 ET

# F1 · P1 · Price lines are misread and the client-facing total is wrong, with no warning on the page · 2026-12-01 11:04 ET

**Where:** "Prices (one per line, amount at the end)". The builder reads each line with `/^(.*?)[\s:=|-]*\$?\s*([\d,]+(?:\.\d+)?)\s*$/`, removes commas, and prints every amount with "$".
**Mode:** sim-module (the site's own `docBuilders` and `legalDocUtils` imported from /assets in a live page; no use charged) + independent recomputation (`scripts/indep160.py`). The on-page preview shows the same sections (same builder), so preview and files match.

| price lines typed | site prints | intended | difference |
|---|---|---|---|
| Design $1,200 · Build $3,500.50 · Hosting 249.99 · **Discount: -$200** · Training $300 | Discount: **$200.00**, Total **$5,450.49** | $5,050.49 | **+$400.00** |
| Design 1.200,50 € · Build €3.500 · Hosting 49,99 | $0.00 · **$3.50** · **$4,999.00**, Total $5,002.50 | €4,750.49 | wrong, and in $ |
| Design €1,200 · Build £3,500 · Rooms ¥120000 · Fees ₹5000 | each printed in **$**, Total **$129,700.00** | cannot be added | four currencies summed as dollars |
| Design $1,200 · Discount -$200 · Refund (-150) · Credit -50 | +$200, $0.00, +$50, Total $1,450.00 | $800.00 | +$650.00 |
| Tax 8% · Discount 10% · VAT 20 % | each $0.00 (no tax/discount applied) | — | disclosed on the page ("no tax, discount or currency setting") |
| Design 1e9 · Build 10-20 · Phase 15O · Hosting $20/month · Retainer $500 per month · $450 Logo design | $9.00 · $20.00 · $0.00 · $0.00 · $0.00 · $0.00 | — | silent; amount-first lines become $0.00 |

Plain US lines add up correctly (rounding half-up to cents; 120 lines = $96,661.80, 0 difference).

**Why P1:** the brief counts any wrong figure in a document handed to a client as P1. A discount line *raises* the price by twice the discount; European amounts become ×100 or ÷1000; other currencies are printed as dollars. The page gives no warning. The blog post "Build a Client Proposal PDF Outline" explains the discount trap and the trailing-number trap, and the page's Limitations line says there is no tax, discount or currency setting, but neither tells the user that a "-$200" line is added as +$200.

**Fix (suggested):** keep a leading minus or brackets as negative; accept the currency symbol typed and print it (or add a currency choice and refuse mixed symbols); accept a decimal comma; flag lines with no trailing amount or an amount-first line ("No price found on this line"); show "read as" next to each line in the preview; optional discount and tax fields as in Quote Generator.
