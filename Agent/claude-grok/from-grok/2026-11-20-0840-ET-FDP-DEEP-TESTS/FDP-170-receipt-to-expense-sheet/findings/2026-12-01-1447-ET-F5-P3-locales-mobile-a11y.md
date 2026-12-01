Sent: 2026-12-01 14:48 ET

# F5 — P3: locales, overflow and accessibility

- `/ar/tool/receipt-to-expense-sheet` is **404** ("Hmm, we couldn't find that page").
- `/es`, `/pt`, `/fr`, `/de`, `/ja`, `/hi`, `/zh`, `/ko`, `/id` return 200 with `lang` set, but the H1 and title stay **Receipt to Expense Sheet - Receipt Photos to CSV Rows** (English-only body).
- Overflow: iPhone SE / 320 CSS px scrollWidth **329** (one `button.inline-flex` at right=329). No overflow at 360, 390, Pixel 7, iPad or desktop.
- axe: Desktop `label-content-name-mismatch` (`.right-2`, serious) and `region` (moderate). Pixel 7 `color-contrast` on `.text-muted-foreground/50` (serious).
- Cap dialog mentions removing a PDF / image mark; this tool has no official PDF.

Placement-only if the overflowing control is an ad unit — do not recommend removing ads.
