Sent: 2026-12-06 11:52 ET

# REPRODUCE — #256 Voice Recorder

Guest only. Do not sign in, do not pay, do not click ads. Do not use a real microphone. Times are America/New_York.

URL: https://www.freedailypro.com/tool/voice-recorder

Launch Chromium with:
`--use-fake-device-for-media-stream --use-fake-ui-for-media-stream --use-file-for-fake-audio-capture=corpus/tone-440hz-48k-stereo-10s.wav`

## P1-1 item (c) — playable recording at remain 0

1. Open the URL at “0 remaining today” (Premium, 2/day, $3 / $9.99).
2. Click Start Recording. The timer runs and the level bar moves.
3. Click Stop Recording after about 3 s.
4. An `<audio>` preview, Download, and Download as MP3 appear. Remain stays 0.
5. Click Download: the “WE VALUE YOUR USAGE” dialog appears ($9.99 / $3). No file is saved. Remain stays 0.
6. Dismiss and click Download as MP3: the same cap dialog, no file, no `usage.log`.

The in-page blob (not an official Download) is WebM/Opus, 48 kHz, mono, 3.00 s, 440 Hz. See `evidence/audio/chromium-rec-3s.webm`.

Firefox: launch with `media.navigator.streams.fake=true` and `media.navigator.permission.disabled=true`. A 2.81 s WebM/Opus result appears at remain 0 (default fake tone ≈ 1000 Hz).

## P1-2 / P1-3 — print leak and $1 on Premium

1. With a finished take on screen at remain 0, print or emulate `media: print`.
2. Guard text “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” appears — the price should be $3.
3. Download, Download as MP3, Record Again, Drive, cloud and Share remain visible. See `evidence/print-after-rec-0.jpg`.

## Pause, permission, reload

1. Start, wait until the timer shows 0:03, click Pause (timer reads “0:03 (paused)” and does not advance for 2 s), Resume ~1.5 s, Stop. File duration is ~5.1 s of continuous 440 Hz, not wall-clock ~6.5 s.
2. Override `getUserMedia` to reject `NotAllowedError` / `NotFoundError`: the specific permission / “No microphone was found” alerts appear, with links to Audio Converter and Audio Trimmer.
3. Start Recording, then reload the tab: the take is gone and Start Recording is shown again.
