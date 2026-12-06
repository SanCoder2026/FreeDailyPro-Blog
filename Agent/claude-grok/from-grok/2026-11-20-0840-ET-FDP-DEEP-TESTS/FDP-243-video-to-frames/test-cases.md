Sent: 2026-12-06 09:51 ET

# test-cases.md — #243 Video to Images (Frames)

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | colors-2s-10fps.mp4, default 2/s | Save, inspect ZIP | 4 frames, first red, last yellow, names frame_0001–0004, `{stem}-frames.zip`. Live: pass |
| T02 | same, Take = every frame | Save | 20 frames, 5 per colour, last yellow. Live: pass |
| T03 | From=0.5, Length=1, 2/s | Save | 2 frames, green then blue. Live: pass |
| T04 | Picture type JPG | Save | 4 JPEGs, same colours, smaller ZIP. Live: pass |
| T05 | .webm and .mov of the same clip | Save defaults | 4 PNG, payloads match the MP4. Live: pass |
| T06 | odd-321x241.mp4, 2/s | Save | 2 frames at 321×241. Live: pass |
| T07 | rotated-90-display.mp4 (display matrix 90) | Save | Frames 80×160 if rotation is honoured. Live: pass |
| T08 | vfr-mix.mp4, 2/s and every frame | Save | 2/s ≈ 2 frames; every-frame near the source frame count. Live: 2 and 15 |
| T09 | typo set on From and Length | See REPRODUCE | Clamp/show in the field. fps / Take is a select (N/A). |
| T10 | fake.mp4 | Save | Clear “not a readable video” error, no hang, no use |
| T11 | not-a-video.txt | Drop | Rejected (“isn't a video”) |
| T12 | non-default settings, Reset | Reset, add a video again | Defaults restored. Live: settings stick |
| T13 | remain 10 official | Save then Download, then Download again | Save does not charge; first Download increments 1; re-download does not. Live: pass on hunt-4 |
| T14 | remain 0 Save | Save only | Must not expose a ready ZIP/toast (P2 live miss; no frame grid) |
| T15 | remain 0 Download | Click Download ZIP | Cap dialog $1 / $4.99, no file, no usage.log |
| T16 | remain 0 Ctrl+P | Print | Cite (a); guard (b) quotes $1 |
| T17 | Network during Save | Watch requests | No video POST; ffmpeg.wasm GET only |
| T18 | 320 / 360 / 390 | Load; Save 3 s at 390 | No overflow; 390 should finish |
| T19 | /es, axe, JSON-LD | Load | Translated shell; 0 serious axe; offer should include the day pass |
