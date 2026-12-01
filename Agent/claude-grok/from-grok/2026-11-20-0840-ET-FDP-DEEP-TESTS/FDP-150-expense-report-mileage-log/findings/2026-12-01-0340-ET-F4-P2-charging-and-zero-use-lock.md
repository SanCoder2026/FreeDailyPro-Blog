Sent: 2026-12-01 03:41 ET

# F4 · P2 · Charging per format, Back up and the 0-use lock

**Evidence:** `live/helper-R1-0304/rec.json`, `live/helper-SPEC-0312/rec.json`, `live/charge/charge.json`, `live/side/side.json`.

**What was measured:**
- **One use per file.** 03:04: PDF → `usage.log`, today 0 → 1. Expenses CSV → `usage.log`, 1 → 2. Mileage CSV → cap dialog. The same happened at 03:12. At 03:31 a real PDF alone took exactly 1 (strip 2 → 1).
- The full report set (PDF + Expenses CSV + Mileage CSV) needs **3** uses; the trial gives 2 a day across all Premium Applications.
- **Back up** runs through the same export gate (`BackupBar` → `checkExport` + download helper). At 0 uses it opens the cap dialog: **locked**. The FAQ says "Use the backup button to save a copy on your own device", and the data is erased when the tab closes.
- **Save profile:** not clickable at 0 uses (a 30 s click timeout).
- **Cap dialog:** "Either pass also unlocks every Professional Tool and removes the 'Created with FreeDailyPro.com' mark…" (cross-tool sentence).
- Word: no use spent when it fails (F1).

**Questions for the owner:**
- one use per report rather than per file?
- Back up allowed at 0?
