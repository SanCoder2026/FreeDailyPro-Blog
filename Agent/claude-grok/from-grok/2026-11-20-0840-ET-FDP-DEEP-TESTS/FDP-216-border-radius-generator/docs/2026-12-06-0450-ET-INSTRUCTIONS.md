Sent: 2026-12-06 04:55 ET

Sent: 2026-12-06 04:50 ET

# #216 Border Radius Generator — package instructions

## What this zip is

Guest deep test of https://www.freedailypro.com/tool/border-radius-generator (Professional, Design & Marketing, C21) run 2026-12-06 in America/New_York. No Admin, no payment, no ads clicked. Official metered Copy CSS is UNVERIFIED-GATED (five fresh contexts opened at remain 0).

## Layout

One top-level folder `FDP-216-border-radius-generator-2026-12-06/` (same name as the zip, without `.zip`).

- `2026-12-06-0450-ET-REPORT.md` — 22-check table, outcomes, hunts, sibling hashes
- `2026-12-06-0450-ET-PRIORITIES.md` — P0/P1/P2 and owner questions
- `2026-12-06-0450-ET-REPRODUCE.md` — steps
- `2026-12-06-0450-ET-test-cases.md` — T01–T30
- `2026-12-06-0450-ET-INSTRUCTIONS.md` — this file
- `src/BorderRadiusGenerator.tsx`, `src/copyText.ts`, `src/useLogToolUsage.ts`
- `live/js/` — tool chunks and maps only (not the full ToolPage bundle)
- `scripts/px216*.mjs` — Playwright
- `evidence/` — screenshots, usage.check JSON, axe, print PDF, pixel diffs
- `cites/` — blog text, YouTube description, W3C §4.5 excerpt, FAQ text, 9elements/CSS-Tricks/MDN excerpts
- `analysis/` — JS hashes, print-guard snippet, pixel-compare.json
- `now/` — raw Playwright JSON

## Retest

```bash
export TZ=America/New_York
node --input-type=module /path/to/scripts/px216-c.mjs
node --input-type=module /path/to/scripts/px216-ff.mjs
```

The scripts `createRequire('/workspace/deep/tools-env/package.json')` for Playwright and axe-core. Point that path at a checkout that has those packages, or set an equivalent. Dismiss the cookie bar with “Reject non-essential” (do not click “Save my choices”). Set sliders with the native HTMLInputElement value setter — assignment to `.value` alone does not always update this React range.

For Copy-at-0, do not call `navigator.clipboard.writeText` as a sentinel after the tool has patched the clipboard; that call is gated and opens the cap dialog itself. Click Copy CSS instead.

If a context opens with remain ≥ 1, take official Copy CSS immediately (save the clipboard text and a screenshot) before closing it. Do not start a new usage hunt after five gated contexts.

## Print-guard check

Professional tools must quote $1. This build does. Do not “fix” it to $3 on this tool.

## WebKit

Not run here. Retest on a machine with Playwright WebKit libraries if a phone/Safari pass is required.

## YouTube file

`cites/youtube/qiZ2M9QBi7I.mp4` is the 69s download. Key frames and a contact sheet are under `evidence/youtube-*.png`. Review notes: `cites/youtube-frame-review.txt`. Do not paste the video title or on-screen artwork wording into suggested copy; cite `video_title_has_free` and those files.
