Sent: 2026-11-30 20:58 ET

# F2 · P1 · Trial pool flickers; cap dialog sentence does not fit this tool

Generated 2026-11-30 20:57 ET.

## Pool
| time (ET) | profile | usage.check | strip | Download |
|---|---|---|---|---|
| 20:28 | probe (Chromium) | allowed:false, 10 | 0 remaining | – |
| 20:30–20:36 | A-chromium, 13 cases | false/10 throughout | 0 remaining | refused (cap dialog) |
| 20:37 | A-firefox, C-chromium | false/10 | 0 remaining | refused |
| ~20:38 | A-webkit | false/10 ×6, then **true/0** once, then false/10 | **0 remaining** the whole time | **1 real download** (m-ctrl) |
| 20:40–20:42 | LF-chromium (no Download clicks) | **true/0** ×7 | – | not tried |
| 20:43 | R-chromium, 5 cases | false/10 ×15 | 0 remaining | refused |
| 20:40–20:47 | matrix geos | – | en-US and ar-SA "10 remaining"; de/fr/hi/ja "0 remaining" | – |

- The same shared egress flips between "allowed, 0 used" and "refused, 10 used" within seconds. A visitor's strip can say "0 remaining" while Download works, or the reverse.
- Logs: evidence/results/*/log.json (`usage` arrays).

## Cap dialog
"Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs and images." The merged .pptx carries no mark (checked: slide XML, docProps, OCR of picture slides). The sentence should be tool-specific (cross-tool known issue).

## Saving at 0
- Save to Google Drive at 0 opens the same cap dialog (gated, good; savePostsMax 238 B).
- Save to my cloud storage → "$4.99 per month, 1 GB … Sign in with your email first" (no sign-in attempted).
- With uses left: not testable (SIGNIN-NEEDED row).

## Fix
One honest per-visitor count (not a shared-IP counter that flickers). Keep the strip and the gate in sync. A cap-dialog line per output type.
