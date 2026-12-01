Sent: 2026-12-01 02:41 ET

# F3 · P2 · Payment details — 2026-12-01 02:40 ET

- **Card box** ("Card Last 4 Digits (optional)", `replace(/\D/g,"").slice(0,4)`, maxLength 4):
  - typed "4111 1111 1111 1234" → **4111**; pasted "4111111111111234" → **4111**;
  - the PDF prints "Card: **** **** **** 4111", i.e. the card's first four digits shown as its ending;
  - the full number is never kept (good). No hint beside the box; the FAQ says "stops at four".
- **UPI reference:** plain text and printed in full. "UTR 4111111111111111 acct 123456789012" was accepted (S15). The placeholder suggests "last 4 digits + date, or UTR number".
- **Not offered:** amount paid, change due, partial payment / balance, tip, discount, time of payment.

**Fix:**
- Keep the last four of a longer entry, or refuse with "Enter only the last 4 digits".
- A hint under UPI ("UTR only; no account numbers").
- Optional Amount paid → Change due.
