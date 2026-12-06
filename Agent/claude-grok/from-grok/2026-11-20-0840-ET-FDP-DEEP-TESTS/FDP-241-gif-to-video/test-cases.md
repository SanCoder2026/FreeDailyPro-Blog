Sent: 2026-12-06 08:35 ET

# test-cases.md — #241 GIF to MP4 / WebM

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | simple-4frame.gif, defaults | Convert, ffprobe, extract last/first frames | H.264 yuv420p 80×80, 4×200 ms, 0.800 s, last centre yellow, +faststart |
| T02 | same, Format=WebM | Convert | VP8 yuv420p 80×80, 4×200 ms, last yellow |
| T03 | variable-delay.gif | Convert, ffprobe frame durations | Should keep 50/150/300/600 ms (sum 1,100 ms). Live: 4×150 ms / 0.600 s (P2) |
| T04 | transparent-move.gif, white then black | Convert, sample corners | White `[255,255,255]` or black `[0,0,0]` as chosen; 6×120 ms |
| T05 | odd-81x61.gif | Convert | Even 80×60 yuv420p, 3 frames, 0.600 s, last yellow |
| T06 | many-40frames.gif | Convert | 40 frames, 3.200 s, 120×80 — not 42 |
| T07 | Plays=3 on simple-4frame | Convert | 12 frames, 2.400 s, last yellow |
| T08 | plays-once.gif | Convert | 4×150 ms, 0.600 s (GIF loop count does not change the file; video plays once) |
| T09 | medium-320x240.gif, Largest width=480 | Convert | Stays 320×240 (no upscale), 20×100 ms |
| T10 | typo set on Plays | See REPRODUCE | Clamp/fallback as tabulated; must not hang or silently fail |
| T11 | fake.gif | Convert, 90 s | Should reject quickly. Live: hangs 90 s (P2) |
| T12 | not-a-gif.txt, still.png | Drop | Reject toast; drop zone remains |
| T13 | Reset after non-default settings | Reset / New | Should restore defaults. Live: settings stick (P2) |
| T14 | Hunt with remain 10 | Convert then Download, then Download again | Convert does not charge; first Download increments 1; re-download does not |
| T15 | remain 0 Convert | Convert only | Must not expose a playable video or ready toast (P1 live miss) |
| T16 | remain 0 Download | Click Download video | Cap dialog $1 / $4.99, no file, no usage.log |
| T17 | remain 0 Ctrl+P | Print | Cite (a); guard (b) quotes $1 |
| T18 | Network during Convert | Watch requests | No GIF POST; ffmpeg.wasm GET only |
| T19 | 320 / 360 / 390 | Load, Convert at 390 | No overflow; 390 Convert of 40 frames should finish |
| T20 | /es, axe, JSON-LD | Load | Translated shell; 0 axe violations; offer should include the day pass (live: $4.99 only) |
