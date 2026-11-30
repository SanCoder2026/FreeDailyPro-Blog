Sent: 2026-11-30 08:19 ET

# F2 (P1) Full-resolution slide pictures can be saved at 0 trial uses, without the trial badge

Generated 2026-11-30 08:19 ET.

## What happens
At 0 uses left (Professional pool 10/10 used all session; strip "Trial: 10 uses/day · 0 remaining today"), Convert to pictures still runs and fills the result grid (`main [aria-label="The pictures"] img`). Each grid picture is the **full-size output** (1920×1080, 2560×1440, 3840×2160 …) as a blob URL, not a thumbnail:

- Right-click → "Save image as" is allowed (no contextmenu block), and the images are draggable (`ctx: true, drag: true` in every result.json grid row).
- In every case the saved grid pictures are **byte-identical** to the members of the zip the tool builds (`sameAsGrid: true` in live/main/imgcheck.json, 26 of 26 cases with output).
- The page also builds the full zip blob in memory before the pass check (captured by the harness hook), so the work is done; only the Download click is gated.
- The shared download code (ToolPage) adds the "Created with FreeDailyPro.com" badge to images on a trial download. The grid pictures carry **no badge** (checked visually, D01 slide 1 in analysis/wk-P01-s1-and-D01.jpg). So the copy you can save at 0 is cleaner than a paid-for trial download.

Owner decision on record: "A real save at 0 uses is P1." This is a real save: 60 slides at Full HD is 60 right-clicks.

## Options (for Santosh)
- Show a smaller preview (e.g. 640 px wide, like the drop preview) in the grid and make the full size only when Download is allowed; or
- draw the trial badge onto the grid pictures when the user has no pass; and
- block contextmenu/drag on the grid as a light extra (not a real control on its own).

## Reproduce
Guest profile with 0 uses → drop S03-layout.pptx → Full HD → Convert to pictures → right-click Slide 1 → Save image as → 1920×1080 JPEG, same bytes as `slide-01.jpg` in the zip.
