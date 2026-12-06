Sent: 2026-12-06 10:03 ET

# test-cases.md — #244 Add Text & Logo to Video

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | colors-2s-audio.mp4, Title “HELLO” | Add to video, probe | 320×240, 2.000 s, H.264+AAC, `{stem}-text.mp4`, text visible after the 0.5 s fade. Live: pass |
| T02 | Meme top and bottom | Add | Both captions present (ink at top and bottom). Live: pass (7.1% ink) |
| T03 | Title, Start 0.5, End 1.0, no fade | Add, sample t=0 / 0.75 / 1.5 | Ink only inside the window. Live: pass |
| T04 | Colour #ff0000, outline on | Add | Red text with a dark outline. Live: pass |
| T05 | Position Top left | Add | Ink in the TL region, not the centre. Live: pass |
| T06 | Long English sentence | Add | Text wraps onto more than one line. Live: pass |
| T07 | Devanagari, Arabic, emoji | Add each | Scripts render (not empty boxes). Live: pass |
| T08 | CJK 你好世界 | Add | Documented CJK error, no generic codec toast. Live: wrong toast, no file |
| T09 | XSS string as text | Add | Painted as glyphs; no dialog. Live: pass |
| T10 | odd-321x241.mp4 | Add | Even-dimension fallback or a clear size error. Live: codec toast, no file |
| T11 | rotated-90-display.mp4 | Add | Rotation honoured (80×160). Live: pass |
| T12 | logo.png | Add logo, Add to video | Logo visible (top-right default). Live: pass |
| T13 | typo set on Start/End | See REPRODUCE | Size / x/y N/A. Start past end gated. Live: see P2 typo |
| T14 | fake.mp4 / .txt | Drop / Add | Clear “not a video” / unreadable; no hang; no use |
| T15 | non-default overlays, Reset | Reset, add a video and Title | Defaults restored. Live: pass |
| T16 | remain 10 official | Add then Download, then Download again | Add does not charge; first Download increments 1; re-download does not. Not measured (device already at 0) |
| T17 | remain 0 Add | Add only | Must not expose a playable video or ready toast (P1 live miss) |
| T18 | remain 0 Download | Click Download video | Cap dialog $1 / $4.99, no file, no usage.log |
| T19 | remain 0 Ctrl+P | Print | Cite (a); guard (b) quotes $1 |
| T20 | Network during Add | Watch requests | No video POST; ffmpeg.wasm GET only |
| T21 | 320 / 360 / 390 | Load; Add at 390 | No overflow; 390 should finish |
| T22 | /es, axe, JSON-LD | Load | Translated shell; 0 serious axe; offer should include the day pass |
