Sent: 2026-12-06 10:03 ET

# REPRODUCE — #244 Add Text & Logo to Video

Guest / fresh profile only. Do not open Admin or payment. Scripts: `scripts/px244.mjs`, `scripts/px244-probe.mjs`, `scripts/inspect-videos.py`. Corpus: `corpus/colors-2s-audio.mp4`, `odd-321x241.mp4`, `rotated-90-display.mp4`, `fake.mp4`, `logo.png`.

## P1 — playable ResultPreview at remain 0

1. Open https://www.freedailypro.com/tool/add-text-to-video on a Professional trial device already at 0 remaining.
2. Drop `corpus/colors-2s-audio.mp4`. Click Title. Set the text to a short word (or leave “Your title”). Click Add to video. Do not click Download.
3. Expected hold: no playable video, no “Overlays added” toast.
4. Actual: toast “Overlays added”; a `ResultPreview` `<video>` (max-h-96, blob URL) is 320×240, duration 2 s, playable. In-page blob evidence/videos/out-remain0.mp4, 22,253 bytes, sha256 `67a84a6c6fd89cc19d62a0ec572835bce0b338fdaa630b59a001362009a74fd7`, H.264+AAC. evidence/convert-at0.png. Firefox: evidence/videos/out-firefox-title.mp4 (22,819 bytes).

## P1 — Ctrl+P item (a)

1. At remain 0, with the cap dialog open, send Ctrl+P / `page.pdf`.
2. Cite (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and addendum `FDP-FIXES-ADDENDUM-219-239`.
3. (b) The print stylesheet quotes $1. PDF text is only the guard sentence. evidence/playwright-print-at0.pdf sha256 `3ecbf506928707badbe3759c53746b2381e05705b1deaaa8d92cd46b1a961bd9`.

## Official Download (not measured)

1. Init a guest context with `fdp-device-id` = `f3e2fdb3-7dcf-4c10-b193-2111a210fe01`.
2. On 2026-12-06 after 09:51 ET this device opened at remain 0 (`usageToday` 10). No Download was clicked. Keep-min 3 was held by spending 0. Re-check remain before any later official attempt.

## P2 — CJK, odd size, fake.mp4

- Title text `你好世界` then Add: generic codec toast, no file. evidence/cjk-blocked.png. Expected: the documented CJK sentence (`hasCjk` already throws it).
- `odd-321x241.mp4` + Title “ODD”: generic codec toast, no file (yuv420p needs even dimensions).
- `fake.mp4`: accepted; Add fails in ~626 ms with the same toast; no hang; no `usage.log`. evidence/fake-mp4-make.png.

## P2 — typo, Reset (Reset passes)

- Start `4.200` or `7.5` on a 2 s clip: Add is disabled, alert “An overlay starts after the video has ended.” evidence/typo-start-4200.png.
- `49,99` in Start or End becomes `4999`.
- Reset after a custom Title (text STICKY, Start 1.2, End 1.8, Top left), then add a video and Title again: defaults return (Start 0, End 0, “Your title”). evidence/sticky-after-reset.png.

## Quality fixtures (passing)

- Default Title: evidence/videos/out-default-title.mp4 (2.000 s, AAC).
- Timing 0.5–1.0: evidence/videos/out-timing.mp4; frames evidence/frames/out-timing-x0.60.png (ink) vs out-timing-x0.00.png / x1.05.png (no ink).
- Meme, wrap, red outline, TL, Devanagari, Arabic, emoji, XSS, logo, rotation: evidence/videos/out-*.mp4 and evidence/frames/.
