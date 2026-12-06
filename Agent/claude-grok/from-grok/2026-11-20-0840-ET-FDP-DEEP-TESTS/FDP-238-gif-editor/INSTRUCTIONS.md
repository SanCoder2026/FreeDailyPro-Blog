Sent: 2026-12-06 07:52 ET

# INSTRUCTIONS — #238 GIF Speed, Reverse & Crop package

Sent: 2026-12-06 07:50 ET (America/New_York)

## What this is

A deep test of https://www.freedailypro.com/tool/gif-editor (Professional, 10 trial uses/day, $1 / $4.99), run 2026-12-06 07:41 ET. Guest profiles only.

## How to read it

- REPORT.md — intent, what the page is, findings, 22-check table, status.
- PRIORITIES.md — P0/P1/P2 and the C14 merge question.
- REPRODUCE.md — exact steps for each issue.
- test-cases.md — reusable cases.
- docs/FIXES.md — one row per defect; first line is the sent stamp. Cite cross-tool (a)/(b) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`.
- evidence/ — screenshots, print PDF, Playwright JSON. `firefox-apply-at0-first.png` is the first Firefox remain-0 Apply.
- analysis/ — JS hashes, print-guard snippet, unit results.
- src/ — extracted GifEditor, gifOps, ffmpegEngine, CropBox, cropMath, media, uiHelpers.
- corpus/ — test GIFs and non-GIF files.
- cites/ — FAQ and banned-word flags (flags only).
- youtube/video-flags.json — no video and no blog.
- scripts/px238.mjs, scripts/px238-outputs-isolated.mjs (Apply each corpus case after forcing defaults; saves evidence/outputs-isolated/) and scripts/unit-gifops.mjs.
- evidence/outputs-isolated/ and analysis/output-isolated-inspect.json — loop, delays, transparency, crop/width and last-frame checks from the remain-0 preview GIFs.

## How to retest

```
node scripts/unit-gifops.mjs
node scripts/px238.mjs
```

The first Apply in a fresh browser profile downloads the ffmpeg engine (~25 MB) and can take a minute; later Applies on a tiny GIF are about a second. Loop, timing, transparency, crop/width and last-frame quality were already read from remain-0 preview GIFs (cases T17–T22). To re-check official DownloadButton bytes and same-file re-download, wait for a guest context with remain > 0 (this run’s five hunts were all 0) and run case T14.

Do not sign in, enter a card, click ads, or post anything.
