Sent: 2026-12-01 12:55 ET

# F3 · P2 · CSV import adds duplicate category lines and negative amounts without a warning · 2026-12-01 12:54 ET

**Verified on the real page** (`live/dom/dom.json` → importOdd; import does not take a use):
- A budget CSV without IDs (the "Blank CSV" route the FAQ recommends: "fill in Category and Planned, and use Import budget CSV") is imported as **new lines even when the category already exists**.
  - Venue planned 7,500 + imported Venue "4.200" → one Venue row of **7,504.20**: two lines summed, and the 4.2 is also misread (F1).
  - Typing the same category on the page is refused ("That category already has a planned amount."), so the two paths disagree.
- `Neg,-300` is imported as **planned -$300** (the page box would turn it into 0), giving a red "Over budget" row with $0 spent.
- The toast reads "6 budget lines imported." with no warnings.
- A CSV downloaded from the tool (with IDs) restores cleanly and the `'` formula guard is removed on import (sim).

**Saved data** (sessionStorage, odd values): no crash. Negative planned (-$400) and a negative expense (-$50) are accepted, and the tiles show "-$400.00 Planned / -$50.00 Spent". Legacy budget keys from the older planner are brought over with the same misreads (`"4.200"` → 4.2, `"1e9"` → 19, `"-300"` → 0).

**Fix (Intent / Outcome):**
- on import, merge a row into an existing category (replace or add, ask once);
- refuse negative planned amounts;
- list changed or refused values in the import message.
