Sent: 2026-12-01 15:01 ET

# F5 — P3: locales, overflow and the share FAQ

- `/ar/tool/rooming-list-planner` is **404**.
- `/es`, `/pt`, `/fr`, `/de`, `/ja`, `/hi`, `/zh`, `/ko`, `/id` return 200 with `lang` set, but the H1 and title stay English: "Rooming List Planner - Hotel Room Block and Rooming List."
- Overflow: 320 CSS px scrollWidth **329** (button at right=329). 360 px scrollWidth 377. None at 390. An iframe at right=1200 is an ad unit — placement only; do not recommend removing ads.
- FAQ: "If each names the other in Shared with and the dates and hotel match, the pair counts as one room." The code (and the guide) count a **one-way** Shared with when dates and hotel match. The FAQ is tighter than the product.

Suggested direction: align the FAQ with the one-way rule, or require mutual names in the code. Locale H1 and `/ar` are site-wide.
