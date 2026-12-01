Sent: 2026-11-30 23:57 ET

# F2 · P1 · Pool flicker, cap dialog text, what is charged (cross-tool)

Generated 2026-11-30 23:57 ET. Logs: evidence/results/*/log.json (`usage`, steps[].usageAfter, steps[].dialog).

| time (ET) | run | usage.check | downloads |
|---|---|---|---|
| 23:11 | probe (Chromium) | **true / 0** (server day had rolled over) | – |
| 23:13 | T-pre (Chromium) | true → usage.log → true / 1 ("9 remaining") | **1 real** (R12 = *sim*) |
| 23:16–23:37 | A (Chromium), side | false / 10 | RALL, E3, EACH, E1 refused |
| 23:40 | B (Firefox) | false / 10 | 4 refused |
| 23:48 | matrix | "0 remaining today" | – |

- Fresh profiles went from "1 used" to "10 used" in about 3 minutes with no further downloads from this box.
- The cap dialog says "You've used today's 10 trial uses" and "Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs and images" on a .pptx tool.
- **Charging:**
  - Pressing "Split into N files" is not charged (no usage call; analytics `insight.hit` only; `funnel.hit` fires on the Download click).
  - One Download click = one `usage.log` (R12 real).
  - "Download all N as ZIP" is a single click on a single Download control, so it should be **one use for N files** (code-read; rerun row). One use per ZIP versus one per file is a decision for the owner (Q).
  - The per-file "Download" buttons in the list are separate clicks, one use each (code-read).
  - "Nothing to split" (whole-deck copy, 1-slide deck) is built and offered, so it is chargeable (F4).
- Saving at 0 uses: Save to Google Drive / cloud need sign-in (SIGNIN-NEEDED row).
