Sent: 2026-12-01 15:57 ET

# F3 — Outputs: CSV, Copy, Ctrl+P (no official PDF) (P2)

There is no Download PDF, Excel or Word control on this page. #171/#172 trial-mark-on-PDF and #158 Word `nodebuffer` are **N/A**. Official files from the 15:47–15:48 ET capture:

- `quotes-template.csv` — UTF-8 BOM, header row only: ID, Vendor, Item, Amount, Currency, Valid until, Status, Rating, Deposit %, Cancellation, Notes. **This empty file cost one trial use.**
- `quote-comparison.csv` — 613 bytes, UTF-8 BOM, columns Item, Vendor, Amount, Currency, Status, Valid until, Above cheapest, Notes. Formula name escaped as `'=HYPERLINK("http://evil.example","x")`. 東京弁当 and مريم للحفلات as UTF-8 text. Amounts stored as plain numbers (`3800`, `200`). Ties both say "cheapest." Expired row: `received (expired)`. Notes "Includes dessert" kept. "Projector, mics, 2 days" quoted correctly.
- Copy — CJK/Arabic kept; both cheapest rows prefixed `*`; formula name **raw** (`=HYPERLINK(...)`). If this is pasted into a spreadsheet, that is formula injection; the CSV path is already guarded.

Ctrl+P (`live/dom/ctrlp-page.pdf`, Chromium print, 2 Letter pages) prints the live form, including 東京弁当 and $3,800.00, **without** a "Created with FreeDailyPro.com" pill, and does not spend a use.
