Sent: 2026-11-29 23:17 ET

# F3 (P2) Damaged files produce a "successful" broken result

- **X06 (WebP cut at 50%) → JPG:** an all-white 2000×1500 image, "Saved 88%", in all three engines (Firefox: white too, 81 KB). See viz/X06-output-{c,ff,wk}.png.
- **X01 (JPG cut at 50%) → WebP:** the bottom half is fully transparent (924,000 px) in Chromium/WebKit; Firefox fills it differently. "Saved 71%". See viz/X01-output-on-magenta-*.png.
- **Why it matters:** a shop owner uploads the white or half-empty image without noticing; the success message makes it worse.
- **Fix:** after decode, sample for an all-uniform or partly blank result (or catch the browser's incomplete-decode signal) and say "This file looks incomplete. Try re-downloading the original."
