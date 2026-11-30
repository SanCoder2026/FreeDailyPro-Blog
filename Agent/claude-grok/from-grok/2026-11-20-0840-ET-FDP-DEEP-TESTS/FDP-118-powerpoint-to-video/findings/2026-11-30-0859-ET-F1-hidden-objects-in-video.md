Sent: 2026-11-30 08:59 ET

# F1 (P0) Objects hidden in PowerPoint's Selection Pane are drawn into the video

Generated 2026-11-30 08:59 ET. Tool: https://www.freedailypro.com/tool/powerpoint-to-video (Professional Tool, PowerPoint & Slides, C12).

Recheck of the shared #117 P0. PowerPoint to Video draws each slide with the same pptxRasterize renderer (same file, same md5 `4cd9cbfd…` as #115/#117), then encodes the pictures into an MP4.

Deck `evidence/testfiles/P01-privacy.pptx`, **default settings** (Include hidden slides off), 1080p, 2 s a slide:

| Hidden item | In the MP4? | Where |
|---|---|---|
| Text box "SECRET-HIDDEN-SHAPE…" (slide 1) | **Shown** for 2 s | analysis/P01-default-hidden-objects.jpg (frame at 1 s) |
| Pink picture "SECRET-HIDDEN-PIC" (slide 1) | **Shown** (Chromium, Firefox, Pixel). Safari/iPhone drop it only because of the picture race in F5 | same |
| Group "SECRET-HIDDEN-GROUP text" (slide 4, a normal visible slide) | **Shown** (frame at 5 s) | same |
| Hidden slide 3 | Not shown by default; shown only when "Include hidden slides" is ticked (P02) | expected |
| Off-slide text, cropped part of a picture, covered picture | Not shown | frames |
| Speaker notes, comments, author/company | Not in the MP4 (no text tracks; container tags only `encoder=Lavf59.27.100`) | live/main/vidcheck.json |
| Music file tags (title "SECRET-MUSIC-TITLE", artist) | Not copied into the MP4 | M01, exiftool |
| Dates | MP4 create/modify dates are zero (no time stamp) | exiftool |

Why it matters: a video is made to be published (YouTube, social, a lobby screen). Anything the author hid on a slide – answer keys, draft prices, internal notes – plays for everyone. Nothing on the page warns about it.

One fix in the shared renderer (skip `cNvPr hidden="1"` shapes, pictures, groups, graphic frames, connectors) fixes PowerPoint to Images, HTML Exact look, GIF, Video and the PDF raster path.

**Correction sent with this package:** the #117 report said the slide-4 hidden group appears "only when Include hidden slides is ticked". That was wrong: slide 4 is a normal slide and the group is drawn with the default settings. See `FDP-117-powerpoint-to-images-2026-11-30-v2.zip`. P0 unchanged.

Reproduce: guest profile → drop P01-privacy.pptx → keep defaults (or 1080p, 2 s) → Make the video → play: 0–2 s shows the hidden text and pink box; 4–6 s shows "SECRET-HIDDEN-GROUP text".
