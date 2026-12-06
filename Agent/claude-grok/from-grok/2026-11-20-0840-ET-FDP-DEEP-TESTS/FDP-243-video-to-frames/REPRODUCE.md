Sent: 2026-12-06 09:51 ET

# REPRODUCE — #243 Video to Images (Frames)

Guest / fresh profile only. Do not open Admin or payment. Scripts: `scripts/px243.mjs`, `scripts/px243-gaps.mjs` (strict wait: processing must start before Download / note counts; leftover toasts are ignored), `scripts/inspect-zips.py`. Corpus: `corpus/colors-2s-10fps.mp4` (and .mov / .webm), `odd-321x241.mp4`, `rotated-90-display.mp4`, `vfr-mix.mp4`, `testsrc-5s-10fps.mp4`, `fake.mp4`.

## P1 — Ctrl+P item (a)

1. At remain 0, with the cap dialog open, send Ctrl+P / `page.pdf`.
2. Cite (a) from `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md` and addendum `FDP-FIXES-ADDENDUM-219-239`.
3. (b) The print stylesheet quotes $1. PDF text is only the guard sentence. evidence/playwright-print-at0.pdf sha256 `96acc9ee51261db6d8770c9ce4285a8739008f2c14e2f9f13b03e23739001673`.

## P2 — results fill at remain 0

1. Open the tool on a Professional trial device already at 0 remaining.
2. Drop `corpus/colors-2s-10fps.mp4`. Leave defaults (2 a second, PNG, original width, From 0, Length 0).
3. Click Save the pictures. Do not click Download.
4. Expected hold: no ready notice, no “pictures saved” toast.
5. Actual: toast “4 pictures saved in a ZIP”; notice “4 pictures are ready in the ZIP (0.0 MB).” No frame images. In-page ZIP 3,642 bytes, `frame_0001.png`–`frame_0004.png`, first red `[218, 40, 38]`, last yellow `[238, 198, 39]`. PNG payloads are identical in Firefox. evidence/convert-at0.png, evidence/zips/out-default-2fps.zip sha256 `fa2e0505ae8afba4eec39eb44003381aac8462ff9ec73d96de5c598c2d43e251`.

## Official Download (measured)

1. Init a guest context with `fdp-device-id` = `f3e2fdb3-7dcf-4c10-b193-2111a210fe01` (hunt 4; remain was 10).
2. Save the default 4-frame ZIP, then click Download ZIP, then click it again.
3. usageToday 0→1, remain 10→9; re-download left remain at 9 (`redownloadCharged` false). Filename `colors-2s-10fps-frames.zip`.
4. In-page blob: official/official-default.zip, 3,642 bytes, sha256 `9d7c2b5093b016936f624acbee7ff20b402b320010f49eda849c1465204f1625` (STORE; PNG payloads match the default isolate).
5. Chromium downloads: evidence/downloads/official-hunt4/ (32,653 bytes each; PNG payloads `5ae812a5…` / `89970081…`; same centres; zip sha differs by DOS time). Keep-min 3 held (remain 9). Do not reuse `eb1b6bf0-…` (already at 0).

## P2 — From past the end, fake.mp4, Reset, typo

- From `4.200` / `7.5` / `1e9` on the 2 s colour clip: generic codec toast, ~530 ms, no log. evidence/typo-from-4200.png.
- `fake.mp4` is accepted; Save fails in ~556 ms with the same codec toast; no hang; no log. evidence/fake-mp4-make.png.
- Reset after Take=10, JPG, 640, From 1.5, Length 2: settings remain when a file is added again. evidence/sticky-after-reset.png.
- `10-20` → `badInput` / empty → treated as 0 (4 pictures). `49,99` → field value `4999`. `-1` on From is clamped to 0 in code; Length `-1` is treated as “to the end.” Length `4.200` / `7.5` / `1e9` clamp to the clip (4 pictures).

## Quality fixtures (passing)

- Every frame: evidence/zips/out-every-frame.zip (20 pictures, last yellow).
- From/Length: evidence/zips/out-from-length.zip (green then blue).
- JPG / MOV / WebM: evidence/zips/out-jpg.zip, out-mov.zip, out-webm.zip (PNG payloads identical across MP4/MOV/WebM).
- Odd size: evidence/zips/out-odd.zip (321×241).
- Rotation: evidence/zips/out-rotation.zip (80×160).
- VFR: evidence/zips/out-vfr.zip (2 at 2/s), out-vfr-every.zip (15).
- Mobile 390: evidence/zips/out-mobile-390.zip (6 JPG, 160×120).
