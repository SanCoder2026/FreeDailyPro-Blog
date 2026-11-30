Sent: 2026-11-30 00:24 ET

# F4 (P2) Small text and numbers change silently at 4x

- **Steps:** drop U03-text-lr4x.png (160×80, made-up invoice lines) → 4x → compare.
- **Result:** "19.99" becomes "10 D0" (crop sheet U03-text-lr4x_png-x4). At 2x from a 320×160 input, the same text is clean and better than Lanczos (26.8 vs 22.9 dB).
- **What the page says:** "Faces, small text, numbers and logos can come out altered" is inside the collapsed "Details" section only. Nothing in the result view.
- **Fix:** a one-line note under the result for 4x (or when the picture looks like text/screenshot): "Small text and numbers can change. Check them, or try 2x." Optionally suggest 2x first for text.
- **Evidence:** analysis/crops/U03-*.png, analysis/scores.json.
