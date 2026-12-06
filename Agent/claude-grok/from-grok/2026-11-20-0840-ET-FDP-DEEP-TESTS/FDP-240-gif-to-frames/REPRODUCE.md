Sent: 2026-12-06 08:21 ET

# REPRODUCE — #240

Corpus is in corpus/ (the #238 / #239 set plus disposal-partial.gif).

Scripts (Playwright + Chromium / Firefox from /workspace/deep/tools-env):
- scripts/px240.mjs — hunts first (official path if remain > 0), product, typo inventory, sticky Reset, fake.gif hang (90 s), Save at 0, Download at 0, Ctrl+P / print guard, payment prompt (no submit), axe, mobile 320/360/390 (including a 40-frame Save on 390), /es, Firefox.
- scripts/px240-outputs-isolated.mjs — every-frame / every 2nd / disposal / transparency / width / From-Length / large 72-frame / typo Save cases. Recovers with Stop/New; reloads if the error boundary is up. Do not remove Sonner toast nodes from the DOM (that can crash the tree).
- scripts/inspect-zips.py — ZIP names, counts, last-frame colours, alpha, disposal pixels.

Key results: now/px240-results.json, now/px240-outputs.json, analysis/zip-inspect.json, analysis/js-hashes.json.

Last frame (correct): evidence/sheets/sheet-out-default.png or hash-compare PNG payloads inside evidence/zips/out-default-simple4.zip.
Disposal (black leftover): evidence/sheets/sheet-out-disposal.png.
