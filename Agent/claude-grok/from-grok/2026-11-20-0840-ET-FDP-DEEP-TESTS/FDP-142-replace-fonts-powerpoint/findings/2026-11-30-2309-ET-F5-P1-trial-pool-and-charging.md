Sent: 2026-11-30 23:10 ET

# F5 · P1 · Trial pool refused; cap dialog text; what is charged (cross-tool)

Generated 2026-11-30 23:09 ET. Logs: evidence/results/*/log.json (`usage`, steps[].dialog, steps[].fdpPosts), evidence/results/*/cap-dialog-*.jpg.

| time (ET) | run | usage.check | downloads |
|---|---|---|---|
| 22:42 | probe | strip "0 remaining today" | – |
| 22:45–22:58 | A Chromium (15 cases) | false / 10 throughout | 7 refused |
| ~22:58 | B Firefox (4 cases) | false / 10 | 4 refused |
| 23:01–23:02 | C Chromium (4 cases) | false / 10 | 3 refused |

- No real download in this package; every output is *sim*. Rerun rows: /workspace/deep/RERUN-AFTER-RESET.md (#142).
- Side probe page text (~22:59 ET) showed "Trial: 10 uses/day · 10 remaining today" before `usage.check` answered; the strip shows a full pool for a moment and then 0.
- Cap dialog: "You've used today's 10 trial uses (shared by all Professional Tools)" to fresh profiles that used none; "Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs and images" on a .pptx tool whose output has no mark.
- **Charging (code + live):**
  - building an output is not charged: each build only sends `funnel.hit` (84 B) once per file; no `usage.log` before Download ✓;
  - nothing to replace (N1, or a font replaced by itself): no file is built and Download stays disabled, so it cannot be charged ✓;
  - an invalid output (F1) is offered for Download like any other, so it would be charged (code-read; the pool blocked a live check);
  - saving at 0 uses: Save to Google Drive / my cloud storage need sign-in → SIGNIN-NEEDED row.
