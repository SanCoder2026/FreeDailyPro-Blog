Sent: 2026-12-01 18:20 ET

# F2 — P2 completeness and join-up

**Result:** reproduced.

- Event project keys: guests, sessions, vendors, quotes, expenses, rooms, tasks, budgets, exhibitors. No merch items, no draw record, no certificate wording.
- Merch initial rows are hardcoded (`pe()`: T-shirt $8 / tote $2.50 MOQ 100). Reload returns those defaults and the 5-guest totals, even if the organiser had changed People.
- Draw names and results are `useState` (+ a ref of discarded times). After reload the box is empty; Ctrl+P printed the placeholder "Ana / Bo / Cy" and "0 entries."
- Guest counting differs by step: pills and "Use my guest list" = all 8; merch empty People = confirmed + attended + plus-ones (5); certificates = 5; labels (blog) = everyone except declined (not live-downloaded).
- Certificates and labels read the guest list, not the prize-draw winners.
- No official-rules or terms PDF is generated. FAQ 6 points at an FTC page and says this is general information, not legal advice. Official blog: "It is not a legal service." Do not treat that as a compliance certificate.
- FAQ "enter things once" / "Save the project file to keep your work" over-claim the floor of what is actually in the project file.
