Sent: 2026-12-01 03:00 ET

# F2 · P2 · Client statement PDF: clipped numbers, long names off the page, drafts shown to the client

**Evidence:** sim-module. The site's `simplePdf-C7CmNw8N.js` and packet builder ran with the Desk's `us()`/`ps()` arguments. Files: `evidence/results/sim/sim-module-packet-*.zip`, page images `img-*.jpg`, and `analysis/ana149.json`.

| case | what printed | problem |
|---|---|---|
| longname | No. "INV-2026-0" for "INV-2026-000000000001-LONG-REF" | the client reads a wrong invoice number |
| specials | No. "=HYPERLI" | same clip |
| longname | subtitle "...of Greater Metropolit" | runs past the right edge; "- as of 2026-12-01" is lost |
| basic | INV-006 **draft** $1,250.50 and Quote Q-7 listed | a statement for the client lists unsent drafts with amounts |
| specials | CJK, Arabic and emoji render in the picture | pdftotext drops them (the PDF reports only Helvetica/WinAnsi), so they can't be searched or copied |

**What passed:**
- Invoiced $3,751.50, Paid $1,750.75, Outstanding $2,000.75 and Overdue $1,250.50 match an independent Decimal calculation exactly.
- Void entries are left out.
- "31d late" is right for a due date of Oct 31, as of Dec 1.
- 120 invoices → 3 pages with the column header repeated and "Page x of 3".
- The manifest SHA-256 and byte counts verify.

**Fix:**
- Wrap or shrink the No. column (or widen it from Status).
- Wrap the subtitle.
- Leave drafts off the client statement by default, or label them "not sent".
