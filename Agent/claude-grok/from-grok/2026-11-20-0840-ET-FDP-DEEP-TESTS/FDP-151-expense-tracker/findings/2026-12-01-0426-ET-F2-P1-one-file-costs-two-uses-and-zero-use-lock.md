Sent: 2026-12-01 04:27 ET

# F2 · P1 · One real download uses both daily Premium uses; every file is charged; Save project is locked at 0

## What happened (real, unpatched page): `live/charge/charge.json`, `live/charge.out`
- **04:09 ET:** a fresh guest showed "**2 remaining today**". I typed 2 entries and clicked **PDF** once.
- **Result:** `expenses.pdf` downloaded (a real file with the "Created with FreeDailyPro.com" line: `live/charge/real-expenses.pdf`). The strip went straight to "**0 remaining today**".
- **Usage calls during that one click:**
  - `usage.check` → allowed, usageToday 0
  - `usage.log`
  - `usage.check` → allowed, **usageToday 1**
  - `usage.check` → not allowed, **usageToday 2**
- The next clicks (CSV, Excel, Save project) all opened the cap dialog "Today's trial uses are done".

## Why (code)
- `ExpenseTracker-*.js`: each export (`dt` CSV, `ut` Excel, `pt` PDF, `ht` ZIP) first calls `logUsageNow()` (ToolPage `ua` → `tryUse`, which **logs one use**).
- It then hands the Blob to the site download helper `xt(blob, name)` **without `{free:true}`**. The helper runs the export gate (`Ea` → `logExportNow`), which **logs a second use**.
- Expense Report (#150) used a check-only pre-gate plus the helper, so a PDF there took exactly 1 use. Here the tool logs **and** the helper logs.

## Effect
- A trial user gets **one file a day, not two**. The plan strip promises "2 uses/day".
- A full set (CSV + Excel + PDF, + ZIP with receipts) needs 6–8 uses.
- The blog says "The CSV export counts as one of your 2 trial usages for the day", which this contradicts.
- **"Every file costs a use, full set > 2": reproduced, and doubled.**

## 0-use lock (reproduced)
- At 0 uses, CSV, Excel, PDF, ZIP **and Save project** open the cap dialog (`live/side/side.json`).
- The help says "save the project file or export if you want to keep them", and receipts are never kept by "Keep my entries in this browser".
- So at 0 the only ways to keep receipts are closed.

## Fix
- Pass `{free:true}` (or the "already counted" flag) to the download helper after `logUsageNow`, or drop the tool's own `logUsageNow` and let the helper count.
- Recheck every tool that calls `logUsageNow` and then the helper.

## Why P1
It charges the trial pool twice for one action, halving the advertised allowance, and it will also hit any metered use.

**Question for the owner (Q2):** should Save project, the user's own data, be outside the pool? And should one export (any or all formats of the same data) count once?
