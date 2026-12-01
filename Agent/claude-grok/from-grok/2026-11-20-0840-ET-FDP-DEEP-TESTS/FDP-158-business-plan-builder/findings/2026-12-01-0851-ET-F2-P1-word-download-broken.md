Sent: 2026-12-01 08:52 ET

# F2 · P1 · Download Word never produces a file · 2026-12-01 08:51 ET

**Where:** 5. Download → "Download Word". The page title, H1 subtitle, meta description and FAQ all promise "Word or PDF".

**Evidence:**
- **sim-module in a real browser** (`scripts/px158-wordprobe.js`, 08:06 ET): the site's own `/assets/docKit-BOzOFB0x.js` imported into a live Chromium page; its Word builder (`a`, internally `Packer.toBuffer`) throws **"nodebuffer is not supported by this platform"**. That error comes from the zip library asking for a Node-only buffer type, so it fails in every browser, for every plan. No use was taken (no gate call).
- **sim-module in Node:** the same error for all 10 input sets; all 10 PDFs build.
- **real:** at 07:45:49 ET and again at 08:16:47 ET with 2 uses left, pressing Download Word gave no file; the second run captured the toast "Couldn't make the Word file. Please try again." No use was taken either time. The PDF then downloaded normally.
- **code:** `DocExport` calls `checkExport()` (a check, no log) before building the file, catches the builder error and shows the toast; the use is logged only when a file is saved, so failed Word attempts are not charged (confirmed live).

**Why P1:** a headline feature named in the title and FAQ is broken on every browser.

**Fix (suggested):** build the Word file with `Packer.toBlob` (or `toArrayBuffer`) in the browser; check the export gate only after the file is built; re-test in Chromium, WebKit and Firefox.
