Sent: 2026-12-06 10:44 ET

# PRIORITIES — #248 Change Video Frame Rate

## P1 — ship first
1. Hold the result at remain 0 (item c). Change frame rate must not present a playable output or a success toast when `usage.check.allowed` is false. Download is already gated; the player is not.
2. Print guard (a): hide Download / Save / New / Share in print media at 0. Leave the $1 wording (already correct here; keep it tier-aware for (b)).

## P2 — next
3. Expose custom fps 1–120 (including 23.976 / 29.97) or stop claiming the engine accepts rates the list does not offer.
4. Reset / New should restore 30 fps.
5. Keep audio duration equal to video duration on very short clips.
6. Fix 320/360 overflow.
7. Finish locale titles, canonicals, and hreflang.
8. Fix the serious `aria-hidden-focus` axe hit.

## P3 — tidy
9. Align title/blurb with the real list (12, 15, 48); show source fps before Change; add a Professional-priced YouTube walkthrough and a blog; link Video Speed Changer; clean stacked toasts and strip wording.

## Already good
Drop/duplicate behaviour matches the FAQ; duration and audio sync on normal clips; VFR→CFR; all listed rates; Firefox byte parity; fake-file handling; live Professional pricing.
