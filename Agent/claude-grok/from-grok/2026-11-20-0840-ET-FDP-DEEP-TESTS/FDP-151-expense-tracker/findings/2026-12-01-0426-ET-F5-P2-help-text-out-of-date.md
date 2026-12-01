Sent: 2026-12-01 04:27 ET

# F5 · P2 · Help, FAQ and badges describe an older tool; two statements about where data lives are wrong

Source: `live/page/expense-tracker.txt` (live page text, all sections opened), `live/side/keep.json`, `live/side/flow.json`.

| Page says | What the tool does |
|---|---|
| FAQ "What does the CSV contain? **Four columns**: Date, Category, Description and Amount… **every field in quotes**" | 14 columns (ID, Date, Description, Type, Category, Vendor, Amount, Currency, Tax type, Tax rate %, Tax included, Income status, Receipt, Notes); quoting only where needed |
| FAQ "Will my expenses survive closing the tab? **Only for this visit**… erased when you close it" + Privacy "They disappear when you close the tab" + badge "Files never stored" | A "Keep my entries in this browser" switch stores entries, budget and filters in localStorage (`fdp-keep:v1:expense-tracker:data`); they survive a new tab and a restart (verified). The switch's own text is accurate; the FAQ, Privacy and badge are not |
| Tips "Export before you close the tab, because **the CSV is the only way** to keep your entries" | Save project, Keep in browser, Excel and ZIP also exist |
| "Put the vendor name in Description" | There is a Vendor (Client for income) field |
| "Total Expenses at the top", "press the plus button" | Tiles are Costs / Income / Net; the button is "Add" |
| "Pick a Categories set: Business… Personal…" | A third set, **Event**, exists |
| "The total and the budget comparison count every entry" | Month and From/To filters limit the totals |
| "Entries live in your project, so the Event Budget Planner, **Profit Margin Calculator, and invoice and receipt tools** all see them" | In the same tab, the Event Budget Planner shows the entry ✔. Profit Margin Calculator, Invoice Generator, Receipt Maker, Freelancer Desk and Expense Report do not show it (`flow.json`) |
| FAQ "Avoid starting a description with =, +, - or @" | Harmless but out of date: the CSV now prefixes such cells with `'` (F10) |

**Why P2:** users decide whether to save from these answers. On a shared computer, "erased when you close it" is wrong once the switch is on. A bookkeeper told "four columns" gets fourteen.

**Fix:**
- Regenerate the FAQ, How-to, Tips and Privacy text from the current feature set.
- Make the privacy line conditional: "Off by default; if you turn on Keep… they stay in this browser until you delete them".
- Badge wording: see Q1.
