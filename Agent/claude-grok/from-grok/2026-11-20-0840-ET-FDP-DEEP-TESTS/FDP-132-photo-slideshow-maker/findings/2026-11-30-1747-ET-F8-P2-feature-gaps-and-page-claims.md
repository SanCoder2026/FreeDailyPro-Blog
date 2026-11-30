Sent: 2026-11-30 17:48 ET

# F8 (P2): what a "slideshow maker" is expected to do, and what the page says

Generated 2026-11-30 17:47 ET. Verified live and in the bundle (PhotoSlideshowMaker-CUdwS5Tk.js), not assumed.

| expected of a photo slideshow maker | here | note |
|---|---|---|
| Output a video (MP4) or GIF | **No.** .pptx only | Page: "Can I make a video? … use PowerPoint to Video on this site … or PowerPoint to GIF". Neither is a link (tool-links.txt has only 4 unrelated "Related PowerPoint tools"). /tool/powerpoint-to-gif exists (200). |
| Music / audio | **No** | Stated clearly ("There is no music or sound"). PowerPoint to Video (#118) adds optional music, so the chain exists but is not linked. |
| Transitions | Fade, Dissolve, Push, Wipe, Zoom, None | Valid `<p:transition>`; LibreOffice reads them as automatic with the right timing (render2.log) |
| Per-slide timing, loop | One time for all slides; loop | `advTm` + `showPr loop="1"`; LibreOffice: endless=true |
| Slide shapes | 16:9, 4:3 | **No portrait 9:16 or square 1:1** for phones/social or a vertical screen. |
| Photos per slide | 1, 2, 4 | Fit or Fill; 3 backgrounds |
| Captions, title slide | Yes | F7 |
| Ken Burns / pan-zoom | No | — |
| Order | Name sort + up/down + remove + add more | Works (C01). No drag-and-drop reorder. |
| Preview | Static slide thumbnails | "does not play the transitions" (stated) |

**Page claims checked:**
- "Photos wider than 2560 pixels are reduced": it is the longer side (tall photos too); GIFs never (F6).
- "photos taken sideways on a phone are turned upright": wrong for WebP (F2).
- "Your photos … are not uploaded": true (F10). Silent on location data (F1).
- "The result has not been checked in desktop PowerPoint" is printed on the page: honest, but on a $3/$9.99 Premium app it reads as unfinished. Q4.
- Cap dialog: see F11.

**Q5:** add MP4/GIF export (or a one-click hand-off to PowerPoint to Video with the music step), portrait/square shapes, per-photo duration.
