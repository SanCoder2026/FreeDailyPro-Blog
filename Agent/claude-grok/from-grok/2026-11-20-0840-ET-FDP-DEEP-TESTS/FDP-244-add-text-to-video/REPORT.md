Sent: 2026-12-06 10:03 ET

# REPORT — #244 Add Text & Logo to Video

## Intent

Deep-test https://www.freedailypro.com/tool/add-text-to-video as the next TEST-ORDER Professional Tool (Video Tools, C15). Confirm the live tier (10/day, $1, $4.99). Compare JS hashes with C14 (`ffmpegEngine` and others) and with C15 sibling #215. Check text rendering (fonts, Unicode/Devanagari/CJK/Arabic RTL/emoji, long wrap, position, timing, colour/outline), output (audio kept, codec/container, duration, odd sizes, rotation), a fake video, Reset, and XSS painted as text. Run the typo set on numeric inputs (size, start, end, x/y). Confirm uploads stay client-side. Measure charging and caps at 0, including Ctrl+P and toasts under the cap. File a preview fill at 0 as a defect (P1 if a playable or full output is exposed). Cite (a) and (b). Use hunt-4 `f3e2fdb3-…` (9 uses at 09:51 ET) for official Download / re-download, keeping at least 3 uses. Cover banned-word flags, mobile 320/360/390, axe, SEO/JSON-LD, blog/FAQ, locales, YouTube, C15 merge, competitors (Kapwing, Clideo, VEED), and AI demand (auto-captions). Guest / fresh profiles only.

## Why

#244 is the first C15 Video Tool after the C14 GIF/frames cluster. `ResultPreview` of a re-encoded MP4 at remain 0 had to be measured against the 2026-12-06 filing rule. Hunt-4 still had uses at 09:51, so official Download was the plan.

## Outcomes

- Live tier: Professional, 10/day, $1, $4.99.
- Path: canvas-drawn overlays + `overlayOutputArgs` (libx264, AAC copy). C14 engine chunks IDENTICAL. Unique wrapper `AddTextToVideo-u6vC5p-g.js` sha256 `a2ab8e5519c594fe51e92e44d9107c6e24d09632df65537c8550632f9e9b947c`. #215 recorded a same-size but different AddTextToVideo chunk.
- Capability: Title, meme, wrap, colour/outline, anchors, Start/End timing (ink at 0.60–0.75 s, none at 0.00 / 1.05 / 1.50), Devanagari, Arabic, emoji, logo, 90° rotation (80×160), audio copy, duration 2.000 s all work. XSS is painted as text; no dialog. CJK and 321×241 fail with the generic codec toast. Reset clears overlays.
- Typo: Size and x/y are N/A (range / select). Start past the end is gated with a correct message. `49,99` becomes 4999. `4.200` / `7.5` parse and, on Start, are blocked when past the end.
- Official: hunt-4 opened at remain 0 (`usageToday` 10). 0 uses spent; official Download not measured; keep-min 3 held.
- Remain 0: playable ResultPreview + “Overlays added” toast (P1), 22,253-byte MP4. Download gated. Ctrl+P (a); print guard (b) quotes $1.
- Mobile overflow at 320/360; 390 flush. `/es` English H1/drop, some Spanish, `lang=es`. axe: 1 serious colour-contrast (6 nodes desktop), 0 at 390. No blog, no YouTube. JSON-LD $4.99 only. No video POST.
- 22-check: 1 PARTIAL, 2 PARTIAL, 3 PASS, 4 PASS, 5 PARTIAL, 6 PARTIAL, 7 PASS, 8 PARTIAL, 9 FAIL, 10 FAIL, 11 PASS, 12 N/A, 13–16 PARTIAL, 17–18 PASS, 19 PARTIAL, 20 PARTIAL, 21 PASS, 22 PARTIAL.

P1s: (1) playable ResultPreview + ready toast at remain 0; (2) Ctrl+P item (a). Item (b) quotes $1 correctly; not a new P1.

Status: DONE. Official Download is BLOCKED only in the sense that hunt-4 was already at 0 (no uses spent).
