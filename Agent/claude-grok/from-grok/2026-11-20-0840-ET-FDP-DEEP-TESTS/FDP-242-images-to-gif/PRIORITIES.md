Sent: 2026-12-06 09:41 ET

# PRIORITIES — #242 Images to GIF

## P0

None.

## P1

1. Hold ResultPreview and the “GIF created” toast when trial uses are at 0. The full 4,226-byte GIF (sha256 `e2efb46c…`, 480×480, last frame yellow) is exposed in Chrome and Firefox, byte-identical. Same miss as #238 / #239 / #241.
2. Cross-tool Ctrl+P at 0: item (a) in `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and addendum `FDP-FIXES-ADDENDUM-219-239`. Print guard (b) already quotes $1 here.
3. Carried from addendum-2: #220 contrast-checker — the line that says reading results does not use a trial use contradicts the trial policy (Orchestrator ruling 2026-12-06 08:31). Remove or reword it and gate the result view at 0. Evidence: `FDP-FIXES-ADDENDUM-2-ITEM-C-219-230` (sha256 `e56e318c…`).

## P2

1. N pictures encode as N+1 frames (last picture twice). Keep last-delay preservation with one workaround, not two.
2. fake.png Make should not use the video / .mov codec toast.
3. Reset/New should restore Width, Playing, Time per picture, and Back and forth.
4. Typo / empty delay: show the clamped value; empty should mean 0.5 s, not 0.02 s.
5. Horizontal overflow at 320 / 360 CSS px (329 / 377).
6. `/es` is an English shell. JSON-LD lists $4.99 only.
7. Size note rounds 4,226 bytes to “0.00 MB”. Leftover ready toast under the cap dialog is confusing but not a second charge.
8. Client-rendered usage strip banned-word flags (cite `unlimited`, the hyphenated ad-free form, and a `free` token; do not quote). Desktop axe colour-contrast (1 serious). No blog / no YouTube.

## P3 / later

- Optional HEIC if the browser can decode it (today it is correctly rejected).
- Optional AI interpolation (not required).
- C14 workshop shell with Edit / Resize / Convert / Split / Stills tabs; pair Video to GIF as the clip-based convert.
