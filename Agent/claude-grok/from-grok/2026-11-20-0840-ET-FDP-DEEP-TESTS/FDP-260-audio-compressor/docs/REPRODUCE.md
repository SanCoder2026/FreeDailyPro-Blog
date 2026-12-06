Sent: 2026-12-06 12:19 ET

# REPRODUCE — #260 Audio Compressor

Guest only. Do not sign in, pay, or call `usage.*` yourself. Do not press Compress Audio unless the strip in that exact context reads 0 remaining (a context that is not at cap will spend a use).

## Item (c) P1 — full MP3 preview at remain 0

1. Open https://www.freedailypro.com/tool/audio-compressor as a guest and confirm the strip reads “0 remaining today.” If it does not, stop.
2. Drop a short uncompressed WAV (this test used a 5 s 48 kHz stereo tone, 960,078 bytes). Drop does not spend a use.
3. Leave Medium selected. Press the exact button “Compress Audio.”
4. ffmpeg runs. A result player appears with a full-length playable MP3 (this run: 5.040 s, 202,605 bytes, 320 kbps, “Reduced by 79%”). A Download button is visible. `usage.log` is not sent; the strip stays at 0 remaining. See `evidence/compress-at-0.jpg` and `evidence/audio/chromium-preview.mp3`.
5. Do not take official Download (keep-min).

## Item (a) print leak (P1-2)

1. At remain 0, with or without a file attached, print (Ctrl+P) or emulate print media.
2. The $1 guard notice appears, but Compress Audio, Reset, Share this tool, and the YouTube play control are still visible. See `evidence/print-at-0.jpg`.

## Item (b) PASS

The print guard text is “Get a $1 day pass…”, which is correct on this Professional page.

## Target size typo set (no Compress click required)

1. Drop a file, switch to Target size, and type `4.200`, `1e9`, `10-20`, `49,99`, `-1`, `7.5` into the MB field.
2. `4.200`, `1e9`, `-1`, and `7.5` are accepted. `10-20` and `49,99` are rejected by `type=number`. Do not press Compress with a typo value.
