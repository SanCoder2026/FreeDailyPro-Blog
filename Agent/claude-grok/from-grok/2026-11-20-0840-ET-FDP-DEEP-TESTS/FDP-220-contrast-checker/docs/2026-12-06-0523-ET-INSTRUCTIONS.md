Sent: 2026-12-06 05:26 ET

Sent: 2026-12-06 05:23 ET

# #220 Color Contrast Checker — package instructions

## What this zip is

Guest deep test of https://www.freedailypro.com/tool/contrast-checker (Professional, Design & Marketing, C21) run 2026-12-06 in America/New_York. No Admin, no payment, no ads clicked. Official metered Copy result / Save as text is UNVERIFIED-GATED (five fresh contexts opened at remain 0).

Shared with #216–#219: `copyText-BXeUstKK.js`, `copy-vNZBaePy.js`, `useLogToolUsage-Bx55g6cz.js`, and the ToolPage print-guard $1 string are byte-identical. This tool’s chunks are `ContrastChecker-CkuEPNIF.js` and shared `colorUtils-V4qYQx5D.js`.

## Layout

One top-level folder `FDP-220-contrast-checker-2026-12-06/` (same name as the zip, without `.zip`).

- `docs/FIXES.md` — one row per defect, P0 first, columns # | Sev | Page/URL | Steps | Expected | Actual | Suggested fix. GATED notes sit below the table. Start here for Claude briefs.
- `2026-12-06-0523-ET-REPORT.md` — 22-check table, outcomes, hunts, sibling hashes
- `2026-12-06-0523-ET-PRIORITIES.md`
- `2026-12-06-0523-ET-REPRODUCE.md`
- `2026-12-06-0523-ET-test-cases.md` — T01–T30
- `2026-12-06-0523-ET-INSTRUCTIONS.md` — this file
- `src/ContrastChecker.tsx`, `src/colorUtils.ts`, `src/copyText.ts`, `src/useLogToolUsage.ts`
- `live/js/` — tool chunks and maps only (not the full ToolPage bundle)
- `scripts/px220.mjs`, `scripts/contrast-math.mjs`
- `evidence/` — screenshots, usage.check JSON, axe, print PDF, YouTube key frames
- `cites/` — blog text, YouTube description + mp4 + frame review, FAQ, WCAG 2.2 excerpts, competitor note, colord vendor extracts
- `analysis/` — print-guard snippet, js-hashes.json, contrast-math.json
- `now/` — raw Playwright JSON

Do not copy a `node_modules` tree into the zip. `contrast-math.mjs` needs a local `colord` install.

## Retest

```bash
export TZ=America/New_York
npm install colord
node /path/to/scripts/contrast-math.mjs
node /path/to/scripts/px220.mjs
```

`px220.mjs` uses `createRequire('/workspace/deep/tools-env/package.json')` for Playwright and axe-core. Dismiss the cookie bar with “Reject non-essential”.

For Copy-at-0, do not call `navigator.clipboard.writeText` as a sentinel after the tool has patched the clipboard. Click Copy result instead.

If a context opens with remain ≥ 1, take official Copy result or Save as text immediately before closing it. Do not start a new usage hunt after five gated contexts.

## Print-guard check

Professional tools must quote $1. This build does. Do not “fix” it to $3 on this tool.

## YouTube file

`cites/youtube/PQPgG-NnfcM.mp4` is the 58s download. Key frames and a contact sheet are under `evidence/youtube-*.png`. Review notes: `cites/youtube-frame-review.txt`. Do not paste the video title, description wording, or on-screen artwork into suggested copy; cite `video_title_has_free` and those files.

## WebKit

Not run here. Retest on a machine with Playwright WebKit libraries if a phone/Safari pass is required.

