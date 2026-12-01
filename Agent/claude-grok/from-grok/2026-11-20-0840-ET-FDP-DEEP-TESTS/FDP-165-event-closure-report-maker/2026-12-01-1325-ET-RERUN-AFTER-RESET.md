Sent: 2026-12-01 13:26 ET

# Rerun after the Professional pool resets · 2026-12-01 13:25 ET

**Needed for charging and the trial mark.** No guest with uses appeared in this run (the pool stayed at 0 from 13:10 ET through packaging). At-0 gates and the uncharged preview were verified. F1 (notes and tax) does not depend on these rows.

Script: `TRIES=70 node scripts/px165-charge.js`. Wait for a guest with 10 uses, Open `fixtures/rich-markers.fdp-project.json` (or Try a sample), then:

| # | step | expected (from code + this run) | check |
|---|---|---|---|
| R1 | strip on load | "10 remaining today" | strip text |
| R2 | Download PDF first | one use? (code: unkeyed `logUsageNow`, then the download helper may gate again) | newLogs; `event-closure-report.pdf` |
| R3 | same PDF again | a further use? (unkeyed `logUsageNow` suggests yes, unlike #163) | newLogs; file |
| R4 | Copy text | one use (code: `gateShare` / `tryUse`; blog says not metered; locked at 0 today) | newLogs; clipboard has the preview |
| R5 | Save project | a use? (locked at 0 today, as #162–#164) | newLogs; `.fdp-project.json` |
| R6 | another Professional tool after these uses | the shared count drops with it | strip text |
| R7 | mark / badge | trial PDF stamped bottom right, "Created with FreeDailyPro.com"; badge should not cover the centred footer or "n / m" | file; render each page |
| R8 | PDF vs preview | same words and figures as the preview; CJK still visible | file vs `[data-testid=cr-preview]` |
