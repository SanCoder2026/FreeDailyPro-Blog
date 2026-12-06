Sent: 2026-12-06 08:35 ET

# PRIORITIES — #241 GIF to MP4 / WebM

## P0

None.

## P1

1. Hold ResultPreview and the “Video created” toast when trial uses are at 0. The full 2,614-byte MP4 (sha256 `148a9934…`, playable 80×80 / 0.800 s) is exposed in Chrome and Firefox today, byte-identical to official Download. Same miss as #238 / #239 (`holdWhenTrialUsed` does not hold).
2. Cross-tool Ctrl+P at 0: item (a) in `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and addendum `FDP-FIXES-ADDENDUM-219-239`. Do not treat this page as a new root cause. Print guard (b) already quotes $1 here.

## P2

1. Preserve variable GIF delays in the MP4/WebM (source 50/150/300/600 ms vs output 4×150 ms / 0.600 s). Use a concat list or `setpts` from parsed delays; `-vsync vfr` is not enough (desktop ffmpeg 7.1.5 with the same graph also flattens PTS).
2. Reject invalid GIF payloads quickly (fake.gif Convert hung 90 s).
3. Reset/New should restore Format, Plays, Transparent areas, and Largest width.
4. Clean Plays typography in the field (the typo set is only clamped at Convert).
5. Horizontal overflow at 320 / 360 CSS px (329 / 377).
6. `/es` is an English shell. JSON-LD SoftwareApplication lists $4.99 only.
7. Size note rounds a 2,614-byte file to “0.00 MB”. Leftover ready toast under the cap dialog is confusing but not a second charge.
8. Client-rendered usage strip banned-word flags (cite `unlimited` and the hyphenated ad-free form; do not quote). No blog / no YouTube.

## P3 / later

- Optional quality or VP9 control (FAQ honestly says VP8).
- Optional AI interpolation / upscale (not required for demand).
- C14 workshop shell with Edit / Resize / Convert / Split tabs; pair Convert with video-to-gif.
