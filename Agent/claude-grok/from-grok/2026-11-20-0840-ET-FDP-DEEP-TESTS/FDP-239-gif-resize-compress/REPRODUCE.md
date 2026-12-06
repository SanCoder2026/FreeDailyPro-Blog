Sent: 2026-12-06 08:02 ET

# REPRODUCE — #239

Corpus is in corpus/ (the #238 set plus gradient-8frame.gif and large-testsrc-640x360.gif).

Scripts (Playwright + Chromium from /workspace/deep/tools-env):
- scripts/px239.mjs — product, typo inventory, sticky Reset, fake.gif hang (90 s), compress at 0, Download at 0, Ctrl+P / print guard, payment prompt (no submit), axe, 5 hunts, mobile 320/360/390, /es, Firefox, a #238 remain check.
- scripts/px239-outputs-isolated.mjs — default / variable / transparent / plays-once / width / colours / fps / target / large-file cases with selects forced to known values after each Reset (Reset does not clear them).
- scripts/px239-official.mjs — reuse of mobile-360 device id; remain was already 0.
- scripts/inspect-gifs.py — sampled frame / delay / loop / hash compare (also vs #238 isolated outputs).

Key results: now/px239-results.json, now/px239-outputs.json, analysis/output-isolated-inspect.json, analysis/js-hashes.json.

Last-frame bug: open evidence/sheets/sheet-src-simple-4frame.gif.png vs sheet-out-default.gif.png, or hash-compare evidence/outputs-isolated/out-default.gif to #238 out2-default.gif.

Target size: out-target1mb-large.gif is 981,620 bytes after a 1 MB target on a 1,133,969-byte source; the on-page note recorded 128 colours.
