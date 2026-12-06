Sent: 2026-12-06 12:25 ET

# REPRODUCE — #261 Volume Booster

Guest only. Do not sign in, pay, or call `usage.*` yourself. Do not press Change volume unless the strip in that exact context reads 0 remaining (a context that is not at cap will spend a use).

## Item (a) print leak (P1-1)

1. Open https://www.freedailypro.com/tool/volume-booster as a guest at remain 0.
2. Optionally drop a short audio file (drop does not spend a use).
3. Print (Ctrl+P) or emulate print media.
4. The $1 guard notice appears, but Change volume, Reset, and Share this tool are still visible. See `evidence/print-at-0.jpg`.

## Item (c) PASS — Change volume at remain 0

1. Confirm the strip reads “0 remaining today.” If it does not, stop.
2. Drop a quiet WAV (this test used a 5 s tone peaking at −33.1 dB).
3. Leave +6 dB and “Prevent distortion” selected. Press the exact button “Change volume.”
4. ffmpeg runs and a “Volume changed” toast appears. The After slot shows “Today's trial uses are used up, so the result is held back….” Download reads “0 remaining today Get a Day Pass to download.” The Before player still plays the original. Peak copy reports “Loudest point before: −33.1 dB · after: −27.1 dB.” `usage.log` is not sent; the strip stays at 0 remaining. See `evidence/change-at-0.jpg`.
5. Do not take official Download (keep-min).

## Item (b) PASS

The print guard text is “Get a $1 day pass…”, which is correct on this Professional page.

## Typo set

N/A. There is no typable number field (chips + bounded slider only).
