Sent: 2026-12-01 17:47 ET

# F1 — P1 typo, import digit-stripping, and unbounded PO tax

**Where:** Compare-quotes form and CSV import (same JS as #174); purchase-order tax box (same engine as #146).

**Live (2026-12-01, America/New_York):** Form `4.200` → $4.20; import `4.200` → $4.20, `1e9` → $19, `10-20` → $1,020. PO tax 8.25% on $760 → $822.70 (correct); 500% → $4,560; `1e9` → $7,600,000,760.

**Why P1:** A wrong cheapest quote or a wrong purchase-order total can be handed to a client, sponsor, board or vendor.

**Suggested direction:** Use one number parser on the form and in import; reject scientific and range strings; validate tax 0–100 like discount. Do not say "free" in any visible line.
