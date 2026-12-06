Sent: 2026-12-06 10:51 ET

# REPRODUCE — #249 Merge Videos

Guest only. Do not sign in, do not pay, do not click ads. Times are America/New_York.

URL: https://www.freedailypro.com/tool/merge-video

## Item (c) PASS — no playable result at remain 0

1. Open the URL at “0 remaining today.”
2. Drop `corpus/src-30fps-2s.mp4` and `corpus/src-24fps-2s.mp4`.
3. Click Merge Videos.
4. A “WE VALUE YOUR USAGE” dialog appears: 10 trial uses shared by Professional Tools, $4.99 monthly, $1 day pass. No result `<video>`, no `usage.log`. Remain stays 0.

Same in Firefox.

## P1-1 — print leak (a)

1. With the page at remain 0 (clips may be listed), print or emulate `media: print`.
2. Guard text “Today’s trial uses are used up. Get a $1 day pass…” appears (price is correct).
3. Open from Google Drive, Merge Videos, Clear, and Share this tool remain visible. See `evidence/print-after-merge-0.jpg`.

## P2 Clear sticky

1. Add two clips, set Output shape to Landscape, tick Fill and Fade, click Clear.
2. Drop two clips again. Shape is still landscape; both boxes stay ticked.

## P2 fade total

1. Two 2-second clips, hard cut: “Total length about 0:04.”
2. Tick Fade: the line becomes “Total length about 0:04 (0.5 s overlap at each join)” — 3.5 s rounded back to 0:04.
3. Add twenty ~0.04 s clips with Fade still on: “Total length about 0:00 (0.5 s overlap…)”.

## P2 overflow / tap reorder

1. Viewport 320, add two clips. The page is wider than the screen (scrollWidth 382).
2. Tap “Move … later” on the first clip: order swaps. There is no drag handle.
