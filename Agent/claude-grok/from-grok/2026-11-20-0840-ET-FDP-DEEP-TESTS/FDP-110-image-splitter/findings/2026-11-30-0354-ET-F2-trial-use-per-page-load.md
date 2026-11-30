Sent: 2026-11-30 03:54 ET

# F2 (P1, code-identical, live rerun pending): one trial use per page load; N tiles = 1 use
- Split calls `pa().logUsageNow()` once per click, before cutting. `tryUse` returns "allowed" with no new charge when the tool is already in the page-level set (index-hBqbr9Mz.js export ef), so **a ZIP of N tiles costs 1 use** (2 or 400 tiles alike) and **further Splits on the same page cost 0 until a reload**.
- Same shared code and bundle hash (`ToolPage-BgjjczZR.js`) whose behaviour #108 measured live: first download → 1/10, more results on the same page → still 1/10, after reload → 2/10.
- Not measurable today: the Professional pool was at 10/10 for the network all session. Real at-0 behaviour confirmed (cap dialog, no file).
- Rerun: `node px110-live.js download` after the 7 PM ET reset (RERUN-AFTER-RESET.md #110). Expected per owner rule: each Split = 1 use, any tile count.
