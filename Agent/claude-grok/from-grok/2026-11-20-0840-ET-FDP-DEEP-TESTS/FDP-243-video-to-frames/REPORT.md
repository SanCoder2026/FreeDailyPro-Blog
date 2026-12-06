Sent: 2026-12-06 09:51 ET

# REPORT — #243 Video to Images (Frames)

## Intent

Deep-test https://www.freedailypro.com/tool/video-to-frames as the next TEST-ORDER Professional Tool (Video Tools, C14). Confirm the live tier (10/day, $1, $4.99). Compare JS hashes with #238–#242, especially #240 `framesArgs` / shared `FramesTool`. Check frame count vs duration × fps, first and last frame accuracy, timestamps at From/Length, VFR, rotation metadata, odd sizes, PNG vs JPG, MP4/MOV/WebM, a fake video (hang?), long/large memory on mobile, ZIP naming and order, and Reset. Run the typo set on From/Length/fps. Confirm uploads stay client-side. Measure charging and caps at 0, including Ctrl+P and toasts under the cap. File a preview fill at 0 as a defect (P1 if full-resolution frames are exposed, P2 otherwise). Cite (a) from the 200–218 list and addendum 219–239, plus (b) if the print guard shows. If a fresh context has uses left, measure official Download and re-download. Cover banned-word flags (cite, do not quote), mobile 320/360/390, axe, SEO/JSON-LD, blog/FAQ, locales, YouTube, C14 merge with #240, competitors, and AI demand. Guest / fresh profiles only.

## Why

#243 is the video-source sibling of #240 (same FramesTool). The extract path and the remain-0 result fill had to be measured live, not assumed. Hunt 4 opened with uses left, so official Download could be taken while keeping at least 3 uses.

## Outcomes

- Live tier: Professional, 10/day, $1, $4.99.
- Path: `FramesTool kind="video"` + `framesArgs` / `framePlan`. Shared C14 chunks and FramesTool IDENTICAL to #240 / #238–#242. Unique wrapper `VideoToFrames-Vmmg9f30.js` sha256 `907dcdbeb42bca3091b3b93d25151c12a2d85afd5abcfd908a2dfe28a124556a`.
- Default 2/s on a 2 s 10 fps colour MP4: 4 frames, first red, last yellow. Every frame: 20. From=0.5 Length=1: green then blue. JPG, MP4/MOV/WebM, odd 321×241, 90° display-matrix (80×160), and VFR all work. ZIP `{stem}-frames.zip`, names ordered `frame_%04d`.
- Official (hunt-4 `f3e2fdb3-…`): Save does not charge; Download increments 1 (remain 10→9); re-download does not charge. Filename `colors-2s-10fps-frames.zip`. Keep-min 3 held. In-page STORE blob 3,642 bytes; Chromium download 32,653 bytes with larger PNG payloads, same centres.
- Remain 0: ready toast + notice + ZIP in memory, no frame images (P2). Download gated. Ctrl+P (a); print guard (b) quotes $1.
- Reset does not clear settings. From past the end and fake.mp4 use the video-codec toast (no hang, no log). Typo: fps is a select (N/A); From/Length as in FIXES row 6.
- Mobile overflow at 320/360; 390 convert of 3 s in 825 ms (6 JPG). `/es` English shell. axe: 1 serious colour-contrast (desktop), 0 at 390. No blog, no YouTube. JSON-LD $4.99 only. No video POST.
- 22-check: 1 PARTIAL, 2 PARTIAL, 3 PASS, 4 PASS, 5 PARTIAL, 6 PARTIAL, 7 PASS, 8 PARTIAL, 9 FAIL, 10 FAIL, 11 PASS, 12 N/A, 13–16 PARTIAL, 17–18 PASS, 19 PARTIAL, 20 PARTIAL, 21 PASS, 22 PARTIAL.

P1s: (1) Ctrl+P item (a). Results at 0 is P2 (no full-resolution frames shown). Item (b) quotes $1 correctly; not a new P1.

Status: DONE.
