Sent: 2026-12-06 09:41 ET

# REPRODUCE — #242 Images to GIF

Guest / fresh profile only. Do not open Admin or payment. Scripts: `scripts/px242.mjs` (hunts, official-known, product, typo, caps, print), `scripts/px242-rest.mjs` / `scripts/px242-gaps.mjs` (strict wait on Download / “GIF size:”, not list thumbs), `scripts/inspect-gifs.py`.

## P1 — full GIF preview at remain 0

1. Open https://www.freedailypro.com/tool/images-to-gif on a Professional trial device already at 0 remaining.
2. Drop `corpus/red.png`, `green.png`, `blue.png`, `yellow.png`. Leave defaults (width 480, 0.5 s, loop forever).
3. Click Make GIF. Do not click Download.
4. Expected hold: no playable/full GIF, no “GIF created” toast.
5. Actual: toast “GIF created: 0.0 MB”; ResultPreview is 4,226 bytes, sha256 `e2efb46c6494fc88ff33a85da9e060784875a6e7f9e871c7f8cbdb2c22a904ec`, 5 frames, last yellow. Same sha in Firefox. No `usage.log`. evidence/convert-at0.png, evidence/gifs/product-default-4color.gif, firefox-default-4color.gif.

## P1 — Ctrl+P item (a)

1. At remain 0, with the cap dialog open, send Ctrl+P / `page.pdf`.
2. Cite (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and addendum `FDP-FIXES-ADDENDUM-219-239`.
3. (b) The print stylesheet quotes $1. PDF text is only the guard sentence. evidence/playwright-print-at0.pdf sha256 `72ccc6e49dfebac86df49be984385efc5bd3e9324b75db4932762a1507875254`.

## Official Download (not measured)

1. Init a guest context with `fdp-device-id` = `eb1b6bf0-ef45-4ecb-b231-dcff4cf67510`.
2. On 2026-12-06 after 08:35 ET this device opened at remain 0 (`usageToday` 10). No Download was clicked. Keep-min 3 was held by spending 0. Re-check remain before any later official attempt.

## P2 — extra last frame and delays

1. Make defaults from the four colour PNGs. Pillow/ffprobe: 5 frames, last two both yellow, delays ~500 ms. evidence/gifs/out-default-4color.gif.
2. Set per-image delays 0.05, 0.15, 0.30, 0.60. Output delays 40/160/320/600/600 ms (5 frames). evidence/gifs/out-variable-delays.gif.
3. 55 pictures at width 240: 56 frames. evidence/gifs/out-many55.gif. Mobile 20 pictures: 21 frames, 1.97 s. evidence/gifs/mobile-390-20.gif.

## P2 — fake.png, Reset, typo

- fake.png + red.png → Make: video-codec toast, ~928 ms, no log. evidence/fake-png-make.png.
- Width 240, Playing once, delay 2, ping-pong on, Reset, add pictures again: settings remain. evidence/sticky-after-reset.png.
- Typo outputs: evidence/gifs/out-typo-4200.gif (5×4200 ms), out-typo-75.gif (~7.5 s), out-typo-comma.gif and out-typo-1e9.gif (5×60000 ms, same sha `d4d88a21…`), out-typo-neg.gif and out-typo-10-20.gif (4 frames at ~0.02 s, same sha `b6da2f99…`).

## Quality fixtures (passing)

- Loop once: evidence/gifs/out-loop-once.gif (no loop, last yellow).
- Ping-pong: evidence/gifs/out-pingpong.gif (R/G/B/Y/B/G + extra G).
- Fit white / fill black: evidence/gifs/out-fit-white-fixed.gif (corners `[255,255,255]`), out-fill-black.gif (no letterbox).
- Transparency: evidence/gifs/out-trans-white-fixed.gif (white matte), out-trans-black-fixed.gif (black matte).
- Mixed formats: evidence/gifs/out-mixed-formats.gif (JPG/PNG/WebP, last yellow).
