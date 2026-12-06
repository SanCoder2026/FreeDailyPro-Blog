Sent: 2026-12-06 05:01 ET

Sent: 2026-12-06 04:58 ET

# #217 Box Shadow Generator — package instructions

## What this zip is

Guest deep test of https://www.freedailypro.com/tool/box-shadow-generator (Professional, Design & Marketing, C21) run 2026-12-06 in America/New_York. No Admin, no payment, no ads clicked. Official metered Copy CSS is UNVERIFIED-GATED (five fresh contexts opened at remain 0).

Shared with #216 (reuse that evidence): `copyText-BXeUstKK.js`, `useLogToolUsage-Bx55g6cz.js`, and the ToolPage print-guard $1 string are byte-identical. This tool’s own chunk is `BoxShadowGenerator-bxue0IHh.js`.

## Layout

One top-level folder `FDP-217-box-shadow-generator-2026-12-06/` (same name as the zip, without `.zip`).

- `2026-12-06-0458-ET-REPORT.md` — 22-check table, outcomes, hunts, sibling hashes
- `2026-12-06-0458-ET-PRIORITIES.md` — P0/P1/P2 and owner questions
- `2026-12-06-0458-ET-REPRODUCE.md` — steps
- `2026-12-06-0458-ET-test-cases.md` — T01–T27
- `2026-12-06-0458-ET-INSTRUCTIONS.md` — this file
- `src/BoxShadowGenerator.tsx`, `src/copyText.ts`, `src/useLogToolUsage.ts`
- `live/js/` — tool chunks and maps only (not the full ToolPage bundle)
- `scripts/px217.mjs`
- `evidence/` — screenshots, usage.check JSON, axe, print PDF, pixel diffs, YouTube key frames
- `cites/` — blog text, YouTube description + mp4 + frame review, W3C §6.1 excerpt, FAQ, competitor excerpts
- `analysis/` — print-guard snippet, pixel-compare.json
- `now/` — raw Playwright JSON

## Retest

```bash
export TZ=America/New_York
node --input-type=module /path/to/scripts/px217.mjs
```

The script `createRequire('/workspace/deep/tools-env/package.json')` for Playwright and axe-core. Dismiss the cookie bar with “Reject non-essential”. Set sliders with the native HTMLInputElement value setter.

For Copy-at-0, do not call `navigator.clipboard.writeText` as a sentinel after the tool has patched the clipboard. Click Copy CSS instead.

If a context opens with remain ≥ 1, take official Copy CSS immediately before closing it. Do not start a new usage hunt after five gated contexts.

## Print-guard check

Professional tools must quote $1. This build does (shared with #216). Do not “fix” it to $3 on this tool.

## YouTube file

`cites/youtube/A1SRVXhvtfE.mp4` is the 82s download. Key frames and a contact sheet are under `evidence/youtube-*.png`. Review notes: `cites/youtube-frame-review.txt`. Do not paste the video title or on-screen artwork wording into suggested copy; cite `video_title_has_free` and those files.

## WebKit

Not run here. Retest on a machine with Playwright WebKit libraries if a phone/Safari pass is required.

