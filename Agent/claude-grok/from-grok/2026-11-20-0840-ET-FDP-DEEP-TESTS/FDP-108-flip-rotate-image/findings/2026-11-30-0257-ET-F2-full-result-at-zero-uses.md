Sent: 2026-11-30 02:58 ET

Sent: 2026-11-30 02:57 ET

# F2 (P1): the full-size result is in the page at 0 uses

**Intent:** at "0 remaining today", a guest can try the tool but not keep the result without a pass.

**Code:** `FlipRotateImage-CNrbrCnA.js` sets the preview to `<img src={canvas.toDataURL()}>` after every click. That is a lossless PNG of the whole result at full size. CSS shows it small (`max-h-64`).

**Observed:**
- **ZZ1 (fresh profile at 10/10, Chromium and WebKit):** drop P02-alpha.png, CW → preview 600×900 (the full result). Download → cap dialog.
- **Z02:** that preview PNG is **pixel-identical** to the paid PNG download of the same picture (D05, turned to match).
- **Z01:** for a JPEG, the preview is a lossless PNG of the result. It's *better* than the paid 0.92 JPEG (48.5 dB between them), and re-encoding it at 0.92 gives the **byte-identical** paid file (sha256 27135bfa… for both).
- For a 12 MP photo the preview is a 25 MB PNG data URL.
- Anyone can right-click → "Save image as" (desktop) or long-press → "Save to Photos" (iPhone).
- The blog says "The preview is a small view for checking direction. The downloaded file keeps the full pixel size", but it isn't small.

**Fix:** render a small preview (≤512 px canvas, or CSS transform of a thumbnail) and build the full result only inside Download after the use is charged. Same pattern as #107 F3 (HEIC preview).
