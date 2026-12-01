Sent: 2026-11-30 22:07 ET

# F3 · P1 · Trial pool flickers; cap dialog text does not fit this tool (cross-tool)

Generated 2026-11-30 22:07 ET. Logs: evidence/results/*/log.json (`usage`, steps[].dialog), evidence/results/*/cap-dialog-*.png.

| time (ET) | run | usage.check | downloads |
|---|---|---|---|
| 21:40 | probe | false / 10 | – |
| 21:42:59 | A-chromium | true / 0 → 1 → 2 | **2 real** (lk-basic, lk-weak); strip 10 → 9 → 8 remaining |
| 21:43:51 | B-chromium (32 cases, nodl) | true / 0 throughout | not attempted |
| 21:54:51 | D-webkit | false / 10, then true / 0 → 1 | lk-basic refused; **2 real** (lk-uni, ul-own-right) |
| 21:54:52 | C-firefox | false / 10 throughout | 3 refused |
| 21:57 | dup (Chromium) | false / 10 | refused |

- Fresh profiles from the same egress get opposite answers within seconds. When allowed, counting is right (1 per download; Lock/Unlock alone is not counted).
- Cap dialog to a fresh visitor: "**You've used today's 10 trial uses** (shared by all Professional Tools)". It is shown to profiles that used none.
- Same dialog: "Either pass removes the '**Created with FreeDailyPro.com' mark from your PDFs and images**." This tool adds no mark: every decrypted output is byte-identical to the input deck.
- Saving at 0: Save to Google Drive / my cloud storage were not exercised at 0 uses (sign-in) → SIGNIN-NEEDED row.

## Fix
One per-visitor count that doesn't flicker; keep the strip and the gate in sync; a tool-specific cap-dialog line (Q3).
