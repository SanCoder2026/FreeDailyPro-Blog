Sent: 2026-12-06 11:52 ET

# PRIORITIES — #256 Voice Recorder

## P1 — ship first
1. Item (c): call `logUsageNow()` / `canStartUse` at the start of `startRecording()` and return if the use is not allowed. Keep the DownloadButton and `downloadBlob` caps, which already work. Honour `holdWhenTrialUsed` if the preview should stay visible.
2. Print guard (a): hide Download / MP3 / Record Again / Drive / cloud / Share in print media at 0.
3. Print guard (b): quote $3 on Premium (the guard still says $1). Keep it tier-aware.

## P2 — next
4. Reshoot the YouTube walkthrough (Premium 2/day, $3 / $9.99, Pause, level bar, Download as MP3; drop “free tool / free uses”; the current video still shows 10 free uses/day).
5. Fix the blog tag and “no paid app” line; add Premium / 2 trial uses / $3 / $9.99.
6. Translate blurb and Start Recording / Microphone; fix ja canonical; add or drop `/ar`.
7. Tighten 320/360 overflow.
8. Add a documented max recording length (or a running size/time notice).

## P3 — tidy
9. Cap-dialog mark sentence; optional JSON-LD day-pass offer; “processing engine” sentence only really applies to MP3 conversion.

## Already good
Fake-mic 440 Hz is preserved in Chromium WebM/Opus at 48 kHz. Pause/resume does not insert silence; the timer stops. Download and Download as MP3 are gated at 0. Denied / no-device messages are specific and point at Converter and Trimmer. Reload mid-take discards the recording, as the FAQ says. Quick Buy is $3, email only. H1 is translated on es/fr/de/pt/hi/ja. axe clean. FAQ matches the engine. Firefox records a playable result with fake-media prefs.
