Sent: 2026-12-06 05:17 ET

Sent: 2026-12-06 05:11 ET

# #219 Color Palette Generator — package instructions

## What this zip is

Guest deep test of https://www.freedailypro.com/tool/color-palette (Professional, Design & Marketing, C21) run 2026-12-06 in America/New_York. No Admin, no payment, no ads clicked. Official metered Copy All is UNVERIFIED-GATED (five fresh contexts opened at remain 0).

Shared with #216–#218 (reuse that evidence): `copyText-BXeUstKK.js`, `copy-vNZBaePy.js`, `useLogToolUsage-Bx55g6cz.js`, and the ToolPage print-guard $1 string are byte-identical. This tool’s own chunk is `ColorPalette-Cvrv6w53.js`.

## Layout

One top-level folder `FDP-219-color-palette-2026-12-06/` (same name as the zip, without `.zip`).

- `2026-12-06-0511-ET-REPORT.md` — 22-check table, outcomes, hunts, sibling hashes
- `2026-12-06-0511-ET-PRIORITIES.md` — P0/P1/P2 and owner questions
- `2026-12-06-0511-ET-REPRODUCE.md` — steps
- `2026-12-06-0511-ET-test-cases.md` — T01–T27
- `2026-12-06-0511-ET-INSTRUCTIONS.md` — this file
- `src/ColorPalette.tsx`, `src/copyText.ts`, `src/useLogToolUsage.ts`
- `live/js/` — tool chunks and maps only (not the full ToolPage bundle)
- `scripts/px219.mjs`, `scripts/harmony-math.mjs`
- `evidence/` — screenshots, usage.check JSON, axe, print PDF, pixel diffs, YouTube key frames
- `cites/` — related-blog text, YouTube description + mp4 + frame review, FAQ, WCAG excerpt, competitor note
- `analysis/` — print-guard snippet, pixel-compare.json, js-hashes.json, harmony-math.json
- `now/` — raw Playwright JSON

Do not copy a `node_modules` tree into the zip. Harmony math needs a local `culori` install (see below).

## Retest

```bash
export TZ=America/New_York
# from a directory that has culori installed (npm install culori)
node /path/to/scripts/harmony-math.mjs
node /path/to/scripts/px219.mjs
```

`px219.mjs` uses `createRequire('/workspace/deep/tools-env/package.json')` for Playwright and axe-core. Dismiss the cookie bar with “Reject non-essential”.

For Copy-at-0, do not call `navigator.clipboard.writeText` as a sentinel after the tool has patched the clipboard. Click Copy All instead.

If a context opens with remain ≥ 1, take official Copy All immediately before closing it. Do not start a new usage hunt after five gated contexts.

## Print-guard check

Professional tools must quote $1. This build does (shared with #216–#218). Do not “fix” it to $3 on this tool.

## YouTube file

`cites/youtube/QYe_8G_2wqs.mp4` is the 78s download (a `.webm` source may also exist next to it; the pack keeps the mp4). Key frames and a contact sheet are under `evidence/youtube-*.png`. Review notes: `cites/youtube-frame-review.txt`. Do not paste the video title, description wording, or on-screen artwork into suggested copy; cite `video_title_has_free` and those files.

## WebKit

Not run here. Retest on a machine with Playwright WebKit libraries if a phone/Safari pass is required.

