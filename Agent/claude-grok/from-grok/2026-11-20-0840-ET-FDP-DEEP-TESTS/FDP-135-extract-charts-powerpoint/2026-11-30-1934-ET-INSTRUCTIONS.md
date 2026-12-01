Sent: 2026-11-30 19:35 ET

# How to use this package (FDP-135 Extract Charts From PowerPoint / extract-charts-powerpoint)

Generated 2026-11-30 19:34 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P1, privacy)**, F2 (P1, trial pool and Drive), F7 (map, shared engines, known-issue retest, PASSes), REPORT.md (22 checks, case matrix), then F3–F6, F8, F9 and Q-owner-questions.md.
2. **Real outputs only:** the pool had reset at 7 PM ET, so every output here is a real download (evidence/results/<run>/out). There are no *sim* captures. Later fresh profiles were refused by the pool (F2); that is a finding, not a gap. Rerun rows: /workspace/deep/RERUN-AFTER-RESET.md and SIGNIN-NEEDED.md (#135 rows).
3. **Evidence:**
   - evidence/results/L*/: log.json (requests, POST sizes, usage answers, strip and fdp-usage-v1 after each step), ui-text.txt, after-drop screenshot, out/ (the real downloads).
   - evidence/results/P*, S-*: pool-log.json, cap dialog text and screenshots, Save screenshots.
   - evidence/analysis: ana135.json (every output: sheets/states, hidden rows/cols, comments, docProps, formulas, canaries, CSV BOM/prefix), lo-open.json, F1-original-workbook-contents.txt, render/ (T03 workbook in LibreOffice).
   - evidence/json: side.json (controls, Save, Share, Quick Buy, head, axe, phones, reload, storage), dup.json, loc.json.
   - evidence/page: expanded page text, JSON-LD, links, JS modules. evidence/matrix: devices, locales, geos, axe.
4. **Test data:** all *-SECRET-135 values, "John Doe", the SSN-shaped number and "Jane Reviewer" are fake. Device IDs, Stripe IDs, OAuth parameters and UUIDs are redacted.
5. **Run notes:** no interruption and no other writers in the work folder. The chartEx deck (T07) is hand-built because no Office is available here. A real Office waterfall is a rerun row.
