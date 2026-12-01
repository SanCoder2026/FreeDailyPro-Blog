Sent: 2026-11-30 22:41 ET

# F5 · P1 · Trial pool flickers; cap dialog text; what is charged (cross-tool)

Generated 2026-11-30 22:41 ET. Logs: evidence/results/*/log.json (`usage`, steps[].dialog, steps[].fdpPosts).

| time (ET) | run | usage.check | downloads |
|---|---|---|---|
| 22:08 | probe | false / 10 ("0 remaining today") | – |
| 22:11–22:27 | A-chromium (35 cases) | false / 10 throughout | 24 refused |
| ~22:29 | B-firefox | true / 0 → 4 | **4 real** (C01, C06, C10, H1) |
| ~22:29 | B-webkit | false / 10 | 4 refused |

- Parallel fresh profiles get opposite answers; when allowed, counting is 1 per download (usage.log 126 B, no file data).
- Cap dialog: "You've used today's 10 trial uses" to a profile that used none; "Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs and images" on a tool whose output carries no mark.
- **Charging:**
  - failed repair (empty, random, password, .ppt, no master): no file, not charged ✓;
  - "Nothing was wrong" (H2, H3): Download disabled, not charged ✓;
  - healthy deck with sections (H1): "repaired" and **charged** (F1);
  - outputs with "still has problems" (C01, C06): **charged**, and they don't open in LibreOffice (F2).
- Saving at 0 uses: Save to Google Drive / my cloud storage need sign-in → SIGNIN-NEEDED row.
