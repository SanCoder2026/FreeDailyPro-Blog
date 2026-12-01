Sent: 2026-12-01 12:55 ET

# F6 · P3 · Display, locale and rounding details · 2026-12-01 12:54 ET

- **German browser** (de-DE): the page opens in USD, and amounts show in US format even after choosing EUR ("€4,200.00", "-€4,182.25"). The FAQ says "Amounts are shown in your choice using your language's number format"; the format follows the project's locale (en-US), not the browser's.
- **JPY** relabel: "¥25,000" next to "¥8,779.26". Yen shown with cents, because the format allows 2 decimals for every currency.
- **3-decimal amounts:** planned `0.004` is kept and shows $0.00. Expense `0.005` counts as $0.01. Each expense is rounded to cents after tax and then summed (standard per-receipt rounding; 0.10 + 0.20 at 8.25% → $0.33, VAT 20% on 33.33 → $40.00).
- **CSV:** comma-separated with dot decimals. In a German/French Excel it opens in one column unless imported. It does have a BOM, CRLF, quoted commas/quotes/newlines and a `'` guard on `= + - @` text.
- **Excel:** "=HYPERLINK(…)" is stored as a text cell (safe); no number formats.
- "Amount already includes any tax" with no project tax does nothing (F2).
- **Expense list** shows the latest 20 with "Showing the latest 20 of 27. All are counted and exported." (good).
- **Over/under:**
  - Remaining 0 shows green.
  - An over line turns red with a full bar.
  - The total tile switches to "Over budget" in red when spent > planned.
  - Two categories over while the total is under shows "Left to spend" in green, with the red rows visible (as designed; the blog explains it).
