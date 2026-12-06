Sent: 2026-12-06 12:19 ET

# PRIORITIES — #260 Audio Compressor

1. P1-1 item (c) — call `logUsageNow()` (or the cap dialog) BEFORE `loadFFmpeg` / `compressAudioToBitrate`. Do not attach a playable MP3 preview or Download control at remain 0.
2. P1-2 item (a) — hide Compress Audio, Reset, Share this tool, and the YouTube play control in print media at remain 0. Keep the $1 guard on Professional; keep it tier-aware for Premium siblings (item (b) is PASS here).
3. P2-5 / P2-6 — typo-safe Target size (reject `1e9` and negatives; cap bitrate) and one consistent file-size ceiling (50 / 200 / 500 MB).
4. P2-1 — reshoot or recut `PNMa1yxUO7A` to the live modes and Professional / trial-uses / $1 / $4.99 wording; fix VideoObject metadata.
5. P2-2 — add Professional / trial-uses / $1 / $4.99 to `/blog/audio-compressor`.
6. P2-3 / P2-4 — locales (leftover English, ja source canonical, `/ar`) and 320/360 overflow.
7. C20 merge: keep size reduction distinct from loudness (#16, #261) and from audio-converter / compress-video. Consider renaming to “Reduce Audio File Size.”
