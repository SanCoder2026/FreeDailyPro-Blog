Sent: 2026-11-30 02:58 ET

Sent: 2026-11-30 02:57 ET

# FDP-108 flip-rotate-image: how to use this package

- **Read first:** REPORT.md (intent, the 22 checks, measurements), then PRIORITIES.md, then findings/ (one page per issue; P3-items.md for details).
- **REPRODUCE.md** has commands and manual steps; **test-cases.md** lists the reusable cases with today's results.
- **evidence/:**
  - json: every live run (download = charging, corpus*/add*/iphone/pixel = outputs, privacy, misc, zero, perf, multidrop, quickbuy, keyboard).
  - analysis: table.txt (one line per output: transform found vs expected, PSNR, alpha, size ratio, privacy tags), analysis.json, genloss.json, jpegtran comparisons.
  - results: real downloads (out/) and sim outputs (sim*/), small ones only.
  - previews: preview PNGs captured from the page (prev*/), including the 0-use ones (Z01/Z02/ZZ1).
  - cases: screenshots (cap dialogs, big files, bad files, multi-drop).
  - testfiles: the corpus (small files; regenerate big ones with make108.py).
  - page: HTML, expanded text, JSON-LD, JS chunks, sibling-tool text (Resize & Crop, Convert Image, Image Filters, Rotate PDF, Screenshot).
  - blog, video (frames, contact sheet, info), and matrix.
- **Constraints kept:** guest only, no sign-in, no card, no ad clicks, no API/MCP, no site changes. The made-up identity "Ola Testperson" / SNTEST7781 / Liberty Island GPS is fake.
- **Trial note:** all 10 real trial uses for this tool were used by the charging run. After that, every fresh profile opened at 10/10 (pooled counter, Q1), so the corpus used "sim" outputs. These are the tool's own export call on the page's full-size preview, and are byte-identical to real downloads where both exist. Rerun on a new UTC day for all-real downloads; the script tries Download first.
- **Retest after fixes:**
  - F1: REPRODUCE 2. Each new saved result must add 1, and Z01 must open the cap dialog.
  - F2: REPRODUCE 3. At the cap, the preview's naturalWidth must be small, and no full-size data URL may be in the DOM.
  - F3: REPRODUCE 4. H04 rows must be unchanged ±2.
  - F4: re-read the FAQ/blog lines and the new video.
  - P3 #5: J04 CW size ≈ jpegtran, and pixels identical after 4×CW.
