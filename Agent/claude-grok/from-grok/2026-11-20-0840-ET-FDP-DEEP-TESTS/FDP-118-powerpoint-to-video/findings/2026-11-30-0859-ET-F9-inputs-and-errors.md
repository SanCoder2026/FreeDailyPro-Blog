Sent: 2026-11-30 08:59 ET

# F9 (P2) Inputs, uploads and error messages

Generated 2026-11-30 08:59 ET.

| Input | Result |
|---|---|
| .pptx | Made in the browser. No upload: no POST bigger than 5 KB except the ad ping (largest 9.3 KB to pagead2) during any .pptx case, including with music |
| .ppt (F01), .odp (F02), .key (F03) | Uploaded to `/api/trpc/presentation.convert` (706 KB, 50 KB, 296 KB), converted, video made. Disclosed on the page ("sent to our server first … deleted right after, up to 30 MB") |
| 87 MB, 60 slides (B02) | Works: 35 s, 12.7 MB, 960×720 |
| 25 slides × 47 s (L02, 19 min 35 s) | Works: 120 s to make, 5.3 MB at 480p |
| Empty, truncated, renamed text (E01–E03) | "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." OK |
| Password-protected deck (E04) | Same "damaged" message. Should say it is password-protected |
| Linked picture that fails (X01) | "This file could not be converted." (F4) |
| Music: text file renamed .mp3 (M03) | **"Processing failed: The subtitles could not be read."** – wrong message (it is music, not subtitles) |
| Music: an .mp4 clip (M04) | "Choose an audio file (MP3, WAV, M4A, AAC, OGG, FLAC)." and Make is disabled. OK |
| Seconds per slide 0.5 or 121 | "Seconds per slide must be between 1 and 120." OK |
| 25 slides × 48 s = 20:00 | Allowed ("Limit 20 minutes") |
| While a big deck is still being read | "There are no slides to put in the video." shows as a red alert for a moment before the slide count arrives – looks like an error |

Engine: ffmpeg.wasm 0.12.10 is downloaded from **cdn.jsdelivr.net** (7.3 MB transfer for the wasm). The page says "the first run downloads the engine (about 25 MB)" and does not say it comes from a third-party CDN (Q5, same as #115).
