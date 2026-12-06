Sent: 2026-12-06 08:02 ET

# REPORT — #239 GIF Resizer & Compressor

Live URL: https://www.freedailypro.com/tool/gif-resize-compress
Live tier (usage.check): Professional, 10/day, $1 day pass, $4.99/month. Strip: “Trial: 10 uses/day · 0 remaining today.” Cap dialog matches.
Date of test: 2026-12-06 (America/New_York). Guest / fresh profiles only.

## What it does

Drop a GIF, pick Width, Frame rate, Colours and an optional Target size, press Compress GIF, compare the size note, download. Target size walks `compressLadder` (colours and fps first, then narrower widths, up to eight encodes). Processing is ffmpeg.wasm in the tab (`@ffmpeg/core@0.12.10`, `@ffmpeg/ffmpeg@0.12.15` from jsDelivr, GET only). Files are not POSTed.

## Shared engine vs #238

Byte-identical `ffmpegEngine`, `gifOps`, `ToolPage` (including ResultPreview), `media`, `uiHelpers`. Unique wrapper only. Re-running #238’s test GIFs here produced byte-identical default, variable-delay and transparency outputs. The last-frame bug, the 500/500 delay collapse, the fake.gif hang, and Reset not clearing settings all reproduce. Shared encoder is the cause.

## Charging and caps

- Upload: unmetered, client-side, no GIF POST.
- Compress: unmetered; at remain 0 it still encodes, toasts “GIF is now 0.00 MB”, and shows a full-resolution result preview (P1).
- Download: gated at 0, no file, no usage.log. Toast remains under the cap dialog.
- Ctrl+P: item (a). Print guard (b) quotes $1 (correct).
- Official Download bytes and same-file re-download: not measured (every dedicated hunt at 0).
- Failed fake.gif Compress: no usage.log (remain already 0).

## Output quality (remain-0 preview blobs)

- Default simple-4frame: last frame red like frame 1, yellow lost; SHA256 matches #238.
- variable-delay: 4 frames 50/150/300/600 → 2 frames 500/500; SHA256 matches #238.
- transparent-move: 6 frames, min alpha 0; SHA256 matches #238.
- plays-once: loop forced to forever (no control).
- Width 240 on 320×240: 240×180, 20 frames, 100 ms, no drops.
- many-40frames at Width 160 (already 120 wide): 42 frames, +20 ms (shared quirk).
- Target 1 MB on a 1.08 MB 640×360 GIF: 0.94 MB (981,620 bytes) at 128 colours, 12 fps, full 640 width — ladder accurate.
- Colours 16 vs 256 on a gradient: 9,133 vs 34,210 bytes.
- Default re-encode of the 1.08 MB file did not shrink (+75 bytes).
- fps 5: 20 → 10 frames, 2000 ms span kept.

## Locales, SEO, a11y, mobile

- /es is an English shell (`lang=es`). fr/de/pt/hi 200; ar 404. hreflang en/es/x-default only.
- JSON-LD SoftwareApplication Offer is $4.99 only. No blog, no YouTube.
- axe (desktop after dialog close, and 390): 0 violations.
- Overflow: 329 at 320, 377 at 360, none at 390.

## Competitors (high level)

- ezgif: broader GIF desk (optimize, lossy, crop, effects, split/merge). This tool is a narrower in-browser target-size / colour / width cutter.
- Kapwing: timeline editor and accounts; heavier than a one-page compressor.
- iLoveIMG: batch image desk; GIF support is not as deep as a dedicated GIF workshop.
A merged FDP GIF workshop (#238 + #239) would be closer to ezgif’s core without leaving the Professional Tools trial model.

## AI demand

Shrinking a GIF to a chat or email cap is a deterministic job. An AI scorer is optional, not required. Keep the ladder; do not pitch this as a generator.

## Status

DONE
