Sent: 2026-12-06 10:38 ET

# PRIORITIES — #247 Add Audio to Video

## P1 — ship first
1. Hold the result at remain 0 (item c). `Make video` must not present a playable output or a success toast when `usage.check.allowed` is false. Download is already gated; the player is not.
2. Print guard (a): hide Download / Save / New / Share in print media at 0. Leave the $1 wording (already correct here; keep it tier-aware for (b)).

## P2 — next
3. Harden numeric typo handling on fade / trim / delay (`4.200`, `1e9`, `10-20`, `49,99`).
4. Pass a real `videoHasAudio` into `AudioPanel` so silent clips get the notice and Mix/Replace is hidden or explained.
5. Mode-aware short-sound notice (silent remainder is Replace-only).
6. Fix 320/360 overflow.
7. Finish locale titles, canonicals, and hreflang.

## P3 — tidy
8. File-size units, “Pro-sized file” wording, fake-mp4 toast, stacked toasts, YouTube walkthrough, blog, Voice Recorder / Video Studio sibling links, banned-word phrasing in the strip.

## Already good
Reset, format coverage, stream-copy, loop/trim/delay/volume, Firefox byte parity, axe 0, live Professional pricing.
