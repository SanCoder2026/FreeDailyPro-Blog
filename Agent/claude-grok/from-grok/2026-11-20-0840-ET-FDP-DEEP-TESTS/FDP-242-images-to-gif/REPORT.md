Sent: 2026-12-06 09:41 ET

# REPORT — #242 Images to GIF

## Intent

Deep-test https://www.freedailypro.com/tool/images-to-gif as the next TEST-ORDER Professional Tool (Video Tools, C14). Confirm the live tier (10/day, $1, $4.99). Compare JS hashes with #238–#241 and identify the ffmpeg path (palette encode would carry #238 last-frame / delay bugs). Check last frame, frame count vs number of images, per-image delay, loop, mixed sizes (fit/fill), mixed formats (PNG/JPG/WebP/HEIC), transparency and dither, order/reorder, 50+ images, mobile memory, fake-image handling, and Reset. Run the typo set on numeric inputs. Confirm uploads stay client-side. Measure charging and caps at 0, including Ctrl+P and toasts under the cap. File a preview fill at 0 as a defect (P1 if the full GIF is exposed). Cite Ctrl+P (a) from the 200–218 list and addendum 219–239, plus (b) if the print guard shows. Reuse device `eb1b6bf0-…` for official Download / re-download, keeping at least 3 uses. End FIXES with the required #220 contrast-checker carry-over (P1 copy defect). Cover banned-word flags (cite, do not quote), mobile 320/360/390, axe, SEO/JSON-LD, blog/FAQ, locales, YouTube, C14 merge (GIF workshop and video-to-gif), competitors (ezgif, GIPHY maker, Kapwing), and AI demand. Guest / fresh profiles only.

## Why

#242 is the stills-to-GIF sibling in C14. Its path had to be measured, not assumed from #238’s palette+encode bugs. A remain-0 full GIF preview violates the Oct 30 trial policy. The known device had 9 uses at 08:35 ET; the floor of 3 had to be kept.

## Outcomes

- Live tier: Professional, 10/day, $1, $4.99.
- Path: `imagesToGifSteps` (canvas PNG concat → palette + encode). Shared C14 chunks IDENTICAL to #238–#241. Unique wrapper `ImagesToGif-DdFklupI.js` sha256 `b2eba751f686eea8d4fef770ddb6560e0914165d6531e9d4b0f50ab159cfb4d5`.
- #238 last-frame *colour* and 40→42 bugs are not reproduced. Last frame of a four-colour GIF is yellow. Variable delays are preserved (±20 ms, hundredths). Loop once vs forever is correct. Fit/fill, white/black mattes, JPG/PNG/WebP, ping-pong, reorder, and 55 pictures work. HEIC is rejected (not offered).
- Frame count is N+1 (extra last frame) on every N tested (4, 3, 2, 20, 55, ping-pong 6). P2.
- fake.png: no hang; wrong video-codec toast. Reset does not clear settings.
- Typo set: `4.200`→4.2 s, `7.5`→7.5 s, `49,99`/`1e9`→60 s, `-1` and `10-20` (empty)→0.02 s (`Number('')` is 0). Field stays visually invalid.
- Uploads: no image POST.
- Known device `eb1b6bf0-…` opened at remain 0 (usageToday 10). 0 uses spent; official Download not measured; keep-min 3 held.
- Remain 0: full GIF preview + “GIF created” toast (P1), same sha on Chrome and Firefox. Download gated. Ctrl+P (a); print guard (b) quotes $1.
- Mobile overflow at 320/360; 390 convert of 20 pictures in 1.97 s. `/es` English shell. axe: 1 serious colour-contrast (desktop), 0 at 390. No blog, no YouTube. JSON-LD $4.99 only.
- Carry-over: #220 contrast-checker P1 copy defect (addendum-2 sha `e56e318c…`).
- 22-check: 1 PARTIAL, 2 PARTIAL, 3 PASS, 4 PASS, 5 PARTIAL, 6 PARTIAL, 7 PASS, 8 PARTIAL, 9 FAIL, 10 FAIL, 11 PASS, 12 N/A, 13–16 PARTIAL, 17–18 PASS, 19 PARTIAL, 20 PARTIAL, 21 PASS, 22 PARTIAL.

P1s: (1) full ResultPreview + ready toast at remain 0; (2) Ctrl+P item (a); (3) carried #220 copy defect.

Status: DONE.
