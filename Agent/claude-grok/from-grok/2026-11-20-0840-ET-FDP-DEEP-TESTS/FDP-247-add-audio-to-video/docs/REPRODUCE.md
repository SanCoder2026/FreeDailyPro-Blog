Sent: 2026-12-06 10:38 ET

# REPRODUCE — #247 Add Audio to Video

Guest only. Do not sign in, do not pay, do not click ads. Timestamps below are America/New_York.

URL: https://www.freedailypro.com/tool/add-audio-to-video

## P1-1 — playable result at remain 0 (item c)

1. Open the URL in a guest window (trial already at “0 remaining today” is enough).
2. Drop `corpus/colors-2s-audio.mp4`, then `corpus/tone-2s.m4a`.
3. Leave Mix at defaults. Click Make video. Wait for the engine (first run can take a minute).
4. Observe: toast “Sound added”; a 2-second `<video controls>` of the result; note “The new sound was mixed with the original.”; teal Download video plus “0 remaining today Get a Day Pass to download”.
5. Click Download video: a Day Pass dialog opens; no file is saved. `usage.log` is not sent on Make.

Same outcome for Replace, loop, trim, silent video, and Firefox. Saved players: `evidence/after-make-0-default.jpg`, `evidence/videos/replace-remain0.mp4`.

## P1-2 — print leak (a)

1. After step 4 above, print (or emulate `media: print`).
2. The guard text “Today’s trial uses are used up. Get a $1 day pass…” appears (price is correct).
3. Download video, Save to Google Drive, Save to my cloud storage, New, and Share this tool remain visible. See `evidence/print-at-0.jpg`.

## P2 typo set

On Fade in (s), type each of: `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5`. Record the stored value and the browser validation message. Repeat on Start in video at (s). See `now/px247-gaps.json` → `typo`.

## P2 silent-video UI

Drop `corpus/silent-2s.mp4` and `corpus/tone-2s.m4a`. Before Make, Mix/Replace and Original sound volume are still shown and the “no sound of its own” notice is missing. After Make, the result note is correct.

## Reset (not a defect)

After setting Replace, fade 2 / 1.5, delay 0.5, loop on, volume 50, click Reset. The drop zone returns and the files/options are gone.
