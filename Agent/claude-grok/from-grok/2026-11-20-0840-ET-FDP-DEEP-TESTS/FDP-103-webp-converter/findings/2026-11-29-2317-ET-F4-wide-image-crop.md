Sent: 2026-11-29 23:17 ET

# F4 (P2) Images wider than 16383 px are silently cropped in Chrome

- **P05 (20000×800 PNG) in Chromium:** the output WebP is 16383×800. The right 3617 px are missing (the left part matches the source, PSNR 39.5). The message reads "94% larger than the original", with no warning. See viz/P05-source-top-chrome-output-below.png.
- **Firefox and WebKit:** "This browser could not encode the image." (generic, no cause).
- **P06 (exactly 16383 px):** fine everywhere.
- **Fix:** check against WebP's 16383 px limit before encoding; offer "Scale to fit 16383 px" (the resize option already exists) or a named error.
