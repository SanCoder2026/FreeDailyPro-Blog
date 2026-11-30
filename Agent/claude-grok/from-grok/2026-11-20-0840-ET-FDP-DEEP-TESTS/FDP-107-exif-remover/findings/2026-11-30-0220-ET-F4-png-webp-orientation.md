Sent: 2026-11-30 02:20 ET

# F4 (P2) Sideways PNG and WebP photos come out sideways

- **Ticked (default):** "Keep the rotation flag so the picture still shows upright". For JPEG the tool writes back a tiny EXIF with Orientation (J04: Rotate 90 CW kept ✓). For PNG (eXIf) and WebP (EXIF), `pe()`/`me()` drop the whole chunk, so **Orientation 6 is lost** and the picture shows sideways (P02, W02 in Chromium and Firefox).
- **Unticked:** JPEG is turned upright ✓ in all three engines. PNG is upright in Chromium/Firefox but **stays sideways in WebKit** (Safari, iPhone, iPad). **WebP stays sideways in Chromium, Firefox and WebKit** (600×900, same as stored). The result line still says "Turned the picture upright and saved it again".
- Cause: `Te()` only compares raw and decoded sizes for JPEG (`Ce()`), so PNG/WebP rely on the browser applying EXIF orientation while decoding, which WebKit doesn't do for PNG and no engine did here for WebP.
- Fix: write back a minimal eXIf/EXIF Orientation for PNG/WebP when ticked; rotate WebP when unticked; verify output dimensions before claiming "upright".
