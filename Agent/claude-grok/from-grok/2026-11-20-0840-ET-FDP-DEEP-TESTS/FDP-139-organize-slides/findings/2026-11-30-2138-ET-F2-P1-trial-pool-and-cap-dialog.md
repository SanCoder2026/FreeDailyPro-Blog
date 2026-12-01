Sent: 2026-11-30 21:39 ET

# F2 · P1 · Trial pool flickers; cap dialog sentence does not fit this tool

Generated 2026-11-30 21:38 ET. Logs: evidence/results/*/log.json (`usage`).

| time (ET) | run | usage.check | downloads |
|---|---|---|---|
| 20:59 | probe | false / 10 | – |
| 21:01:34 | T-chromium | true / 0 → 1 | **1 real** (o-del3) |
| 21:01:52 | A-chromium (10 cases) | false / 10 throughout | refused |
| 21:06:55 | A-firefox | true / 0 → 4 | **4 real** |
| 21:06:53 | A-webkit | false / 10 ×9, then true / 0 → 1 | 1 real (o-mixed), 3 refused |
| 21:06:52 | B-chromium | false / 10 | refused |
| 21:12:04 | C-chromium | true / 0 → 1 | **1 real** (o-big) |
| 21:12:35 | R-chromium (8 cases) | false / 10 | refused |
| 21:35 | D-chromium | false / 10 | refused |

- From the same egress, parallel profiles get opposite answers within seconds. When allowed, counting is right: 1 per download, and nothing is charged for "Make new presentation" alone.
- The strip on refused profiles reads "0 remaining today" for a visitor who has never used the site.
- Cap dialog: "Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs and images". The .pptx output has no mark. The sentence should be per output type (cross-tool).
- Saving at 0: Save to Google Drive → the same cap dialog (gated, largest POST 236 B). Save to my cloud storage → "$4.99 per month … Sign in with your email first" (not signed in).

## Fix
One per-visitor count that doesn't flicker; keep the strip and the gate in sync; a tool-specific cap-dialog line.
