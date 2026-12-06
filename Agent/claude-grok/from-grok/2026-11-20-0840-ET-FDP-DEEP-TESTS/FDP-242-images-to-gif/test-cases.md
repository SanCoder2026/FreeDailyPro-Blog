Sent: 2026-12-06 09:41 ET

# test-cases.md — #242 Images to GIF

| ID | Input | Steps | Expected |
|---|---|---|---|
| T01 | red/green/blue/yellow PNG, defaults | Make, inspect frames | 4 frames, ~500 ms, loop forever, last yellow. Live: 5 frames (P2 extra last), colour and delays otherwise ok |
| T02 | per-image delays 0.05/0.15/0.30/0.60 | Make, inspect | Delays preserved (hundredths). Live: 40/160/320/600 + extra 600 ms |
| T03 | Playing = once | Make | No infinite loop. Live: Pillow loop is null; still 5 frames |
| T04 | Back and forth | Make four colours | Order 0,1,2,3,2,1. Live: that order plus an extra last green |
| T05 | wide JPG, square PNG, tall WebP, Fit white, 1:1 240 | Make | Letterbox white, whole picture kept |
| T06 | same, Fill | Make | Crop to cover, 240×240 |
| T07 | red.jpg, green.png, blue.webp, yellow.png | Make | All accepted, last yellow |
| T08 | two transparent PNGs, white then black bg | Make | Transparent areas use the chosen matte |
| T09 | 55 small PNGs, width 240 | Make | 55 frames (live: 56), finishes without a crash |
| T10 | typo set on Time per picture | See REPRODUCE | Clamp/show in the field; empty = 0.5 s. Live: see P2 typo row |
| T11 | fake.png + a real PNG | Make | Clear image error, no hang, no use |
| T12 | .txt, .gif, .heic | Drop | Rejected (HEIC is not offered) |
| T13 | non-default settings, Reset | Reset, add pictures | Defaults restored. Live: settings stick |
| T14 | remain 10 official | Make then Download, then Download again | Make does not charge; first Download increments 1; re-download does not. Not measured (device already at 0) |
| T15 | remain 0 Make | Make only | Must not expose the full GIF or ready toast (P1 live miss) |
| T16 | remain 0 Download | Click Download GIF | Cap dialog $1 / $4.99, no file, no usage.log |
| T17 | remain 0 Ctrl+P | Print | Cite (a); guard (b) quotes $1 |
| T18 | Network during Make | Watch requests | No image POST; ffmpeg.wasm GET only |
| T19 | 320 / 360 / 390 | Load; Make 20 pictures at 390 | No overflow; 390 should finish |
| T20 | /es, axe, JSON-LD | Load | Translated shell; 0 serious axe; offer should include the day pass |
