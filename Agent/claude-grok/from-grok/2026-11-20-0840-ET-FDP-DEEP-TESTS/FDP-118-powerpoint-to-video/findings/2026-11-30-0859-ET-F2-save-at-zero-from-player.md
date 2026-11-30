Sent: 2026-11-30 08:59 ET

# F2 (P1) The finished video can be saved at 0 trial uses from the player

Generated 2026-11-30 08:59 ET.

At 0 trial uses (Professional pool 10/10 used all session), Make the video still runs and shows the result in a `<video controls>` player with a blob URL:

- The player has no `controlsList="nodownload"` (`controlsList: null` in every result.json), so Chrome/Edge show **Download** in the player's ⋮ menu; right-click → **Save video as** is allowed (`contextMenuAllowed: true`); iPhone/Mac Safari offer save/share from the player.
- The blob behind the player is **byte-identical** to what the Download button would save (`sameAsImg: true` for every case in Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 runs).
- Videos never get the "Created with FreeDailyPro.com" badge: the shared badge code only marks PDFs and images (`ut()` returns null for video/mp4). So the player copy is the full paid-quality file.
- Only the Download button is gated (cap dialog: "Today's trial uses are done…").

Owner decision on record: a real save at 0 uses is P1. This is the same pattern as #115 (GIF via "Save image as") and #117 (full-size pictures).

Options (for Santosh): show a lower-resolution or badged preview until a use is taken; set `controlsList="nodownload"` and block contextmenu as a light extra (not a real control on its own); or gate Make the video itself when the pool is 0 (Q1).
