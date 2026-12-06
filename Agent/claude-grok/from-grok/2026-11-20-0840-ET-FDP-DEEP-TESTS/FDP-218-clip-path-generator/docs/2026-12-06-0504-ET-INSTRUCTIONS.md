Sent: 2026-12-06 05:06 ET

Sent: 2026-12-06 05:04 ET

# #218 CSS Clip-Path Generator — package instructions

## What this zip is

Guest deep test of https://www.freedailypro.com/tool/clip-path-generator (Professional, Design & Marketing, C21) run 2026-12-06 in America/New_York. No Admin, no payment, no ads clicked. Official metered Copy CSS is UNVERIFIED-GATED (five fresh contexts opened at remain 0).

Shared with #216 and #217 (reuse that evidence): `copyText-BXeUstKK.js`, `useLogToolUsage-Bx55g6cz.js`, and the ToolPage print-guard $1 string are byte-identical. This tool’s own chunk is `ClipPathGenerator-DczSH322.js`.

## Layout

One top-level folder `FDP-218-clip-path-generator-2026-12-06/` (same name as the zip, without `.zip`).

- `2026-12-06-0504-ET-REPORT.md` — 22-check table, outcomes, hunts, sibling hashes
- `2026-12-06-0504-ET-PRIORITIES.md` — P0/P1/P2 and owner questions
- `2026-12-06-0504-ET-REPRODUCE.md` — steps
- `2026-12-06-0504-ET-test-cases.md` — T01–T25
- `2026-12-06-0504-ET-INSTRUCTIONS.md` — this file
- `src/ClipPathGenerator.tsx`, `src/copyText.ts`, `src/useLogToolUsage.ts`
- `live/js/` — tool chunks and maps only (not the full ToolPage bundle)
- `scripts/px218.mjs`
- `evidence/` — screenshots, usage.check JSON, axe, print PDF, pixel diffs, YouTube key frames
- `cites/` — blog text, YouTube description + mp4 + frame review, W3C excerpts, FAQ, MDN/CSS-Tricks, Clippy note
- `analysis/` — print-guard snippet, pixel-compare.json, js-hashes.json
- `now/` — raw Playwright JSON

## Retest

```bash
export TZ=America/New_York
node --input-type=module /path/to/scripts/px218.mjs
```

The script `createRequire('/workspace/deep/tools-env/package.json')` for Playwright and axe-core. Dismiss the cookie bar with “Reject non-essential”.

For Copy-at-0, do not call `navigator.clipboard.writeText` as a sentinel after the tool has patched the clipboard. Click Copy CSS instead.

If a context opens with remain ≥ 1, take official Copy CSS immediately before closing it. Do not start a new usage hunt after five gated contexts.

## Print-guard check

Professional tools must quote $1. This build does (shared with #216/#217). Do not “fix” it to $3 on this tool.

## YouTube file

`cites/youtube/Eby6qlJTJZU.mp4` is the 79s download. Key frames and a contact sheet are under `evidence/youtube-*.png`. Review notes: `cites/youtube-frame-review.txt`. Do not paste the video title or on-screen artwork wording into suggested copy; cite `video_title_has_free` and those files.

## WebKit

Not run here. Retest on a machine with Playwright WebKit libraries if a phone/Safari pass is required.

## Clippy

A live fetch of https://bennettfeely.com/clippy/ from this box returned no body. The completeness comparison uses the well-known public feature set (see `cites/clippy-bennettfeely-note.txt`).

