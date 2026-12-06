Sent: 2026-12-06 08:21 ET

# REPORT — #240 GIF to Images (ZIP)

Live URL: https://www.freedailypro.com/tool/gif-to-frames
Live tier (usage.check): Professional, 10/day, $1 day pass, $4.99/month. Strip: “Trial: 10 uses/day · 0 remaining today.” Cap dialog matches.
Date of test: 2026-12-06 (America/New_York). Guest / fresh profiles only.

## What it does

Drop a GIF, choose every frame or every 2nd/3rd/5th/10th, PNG or JPG, optional max width and From/Length in seconds, press Save the pictures, download one ZIP named `{stem}-frames.zip`. Pictures are `frame_0001.png` (or `.jpg`) in order. Up to 600 pictures. ffmpeg.wasm in the tab; files are not POSTed. Frame timing is not written into the ZIP (disclosed).

## Shared engine vs #238 / #239

`ffmpegEngine`, `gifOps`, `ToolPage`, `media`, `uiHelpers` are byte-identical. This tool uses `framesArgs` (`-vsync 0` for every-frame) rather than the palette encode path, so the last-frame swap and the 40-to-42 count bug do **not** show here. Last frame of the 4-frame test GIF is yellow, as in the source. 40-frame clip stays 40. Variable-delay clip yields 4 pictures (delays themselves are not stored). fake.gif hang and sticky Reset do still appear (shared drop/accept and local React state, not the encoder).

## Charging and caps

- Upload: unmetered, client-side, no GIF POST.
- Save: unmetered; at remain 0 it still builds the ZIP, toasts success, and shows the count/size notice, but does not display frames (P2 results fill, not P1).
- Download: gated at 0, no file, no usage.log. Toast remains under the cap.
- Ctrl+P: item (a). Print guard (b) quotes $1 (correct).
- Official Download and same-file re-download: not measured (hunts at 0) for #240, #239, or #238.

## Output quality (remain-0 ZIP blobs)

- simple-4frame: 4 PNGs, last frame correct, names `frame_0001`–`frame_0004`, sorted.
- many-40frames: 40 PNGs; every 2nd: 20.
- variable-delay: 4 PNGs (no delay metadata, as documented).
- transparent PNG: alpha 0 kept. JPG: transparent areas became white, not the documented black.
- disposal-partial: not full composites (leftover area is black).
- Width 320 on 640×360 72-frame: 72 pictures at 320×180. Full-size: 72 at 640×360, 1.8 MB ZIP.
- From 0.5 / Length 0.8 on a 2 s 20-frame GIF: 8 pictures.
- 390 px viewport: 40-frame Save finished in 1.1 s, no overflow after upload.

## Locales, SEO, a11y, mobile

- /es is an English shell (`lang=es`). fr/de/pt/hi 200; ar 404.
- JSON-LD Offer is $4.99 only. No blog, no YouTube.
- axe (desktop after dialog close, and 390): 0 violations.
- Overflow: 329 at 320, 377 at 360, none at 390.

## Competitors and AI

ezgif split is the main comparison (often includes a filmstrip and can expose delays). Kapwing is a broader editor. This tool is a narrower in-browser ZIP packer. AI is not required for a deterministic split. Demand is real.

## C14 merge

Keep the splitter. Tightest sibling is Video to Images (same FramesTool). A GIF workshop with #238 / #239 can still add a “Save frames” tab without folding this away; the encode bugs of those two tools do not apply here.

## Status

DONE
