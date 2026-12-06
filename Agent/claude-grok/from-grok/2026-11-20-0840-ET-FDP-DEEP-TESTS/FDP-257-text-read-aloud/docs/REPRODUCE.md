Sent: 2026-12-06 12:04 ET

# REPRODUCE — #257 Text Read Aloud

Guest only. Do not sign in, pay, or spend a use.

## Item (a) print leak (P1-1)

1. Open https://www.freedailypro.com/tool/text-read-aloud as a guest at remain 0.
2. Print (Ctrl+P) or emulate print media.
3. The notice “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” appears (item (b) price is correct here).
4. Speak, both Quick Buy buttons, and Share this tool are still visible. See `evidence/print-at-0.jpg`.

## Item (c) PASS — Speak at remain 0

1. If the browser has no voices, Speak stays disabled and the no-voices alert is shown (headless Chromium/Firefox: 0 voices). Inject or use a browser that reports voices.
2. Paste any sentence and press Speak.
3. The Professional cap dialog opens ($4.99 / $1). Speech does not start. The sentence reader does not appear. Remain stays 0. No `usage.log`. No success toast. See `evidence/speak-at-0.jpg` and `evidence/firefox-speak-at-0.jpg`.

## Locales / mobile / axe

- `/es` (and fr/de/pt/hi/ja): H1 and Speak stay in English; `/ar` is 404; raw `/ja` canonical points at the English URL.
- 320 and 360 overflow horizontally; 390 does not.
- axe: unnamed Speed/Pitch/Volume sliders and unnamed Voice combobox.
