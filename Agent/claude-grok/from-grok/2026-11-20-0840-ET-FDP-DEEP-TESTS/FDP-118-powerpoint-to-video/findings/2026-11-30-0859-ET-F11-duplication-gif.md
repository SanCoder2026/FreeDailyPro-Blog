Sent: 2026-11-30 08:59 ET

# F11 Duplication and merge with PowerPoint to GIF (owner question)

Generated 2026-11-30 08:59 ET.

PowerPoint to Video and PowerPoint to GIF are **one component** (`PowerPointToMedia`, kind "mp4" or "gif"), same renderer, same ffmpeg engine, same intake, same per-slide times and deck timings. Differences: Video has 480p/720p/1080p, music and fade; GIF has width 400/640/800, loop, a 90 s limit and a palette step (with the #115 colour bug).

| | PowerPoint to Video | PowerPoint to GIF |
|---|---|---|
| Search intent | "ppt to mp4", "powerpoint to video" | "ppt to gif" |
| Output | MP4 H.264, up to 20 min | GIF, up to 90 s |
| Shared bugs | F1 hidden objects, F4 linked fetch, F5 Safari blanks, save at 0, per-page-load charging | same |

Suggestion: keep both pages (different search intent, different file types), and add a one-click switch ("Make a GIF instead" / "Make a video instead") that keeps the dropped deck and times. Fix shared bugs once in PowerPointToMedia / pptxRasterize. Presentation Converter and PowerPoint to Images do not make video.
