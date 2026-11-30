Sent: 2026-11-29 23:17 ET

Sent: 2026-11-29 23:17 ET

# INSTRUCTIONS: how this package was produced, and how to use it

- **Brief (Santosh, 10:29 PM ET):** deep-test #103 webp-converter.
  - Cover: conversion both ways, lossy/lossless, transparency, animation, quality vs size, large files, batches/zip, corrupt/renamed files, colour profiles, C05 claims, Copy, trial charging per download (per page load = P1), privacy (P0 first).
  - Reuse the #102 shared-converter findings.
  - Ads are placement fixes only. Owner/policy items are questions.
- **Work folder:** requested /var/tmp/deep-work/103-webp. A `.OWNER` marker was written, and no other agent's processes or files were seen there.
- **Interruption:** the box was replaced at about 22:43 ET and /var/tmp was wiped (scratch and tool installs). The work moved to /workspace/deep/103-webp-work, and /var/tmp/deep-work/103-webp is now a symlink to it.
  - Browsers, exiftool and ImageMagick were reinstalled.
  - The corpus and ICC were rebuilt (mkicc.py, make103.py).
  - **Every live run was redone after the wipe;** nothing from before it is used.
- **Test data:** synthetic only. The "Display-P3-like" ICC is home-made (P3 primaries, gamma 2.2), not Apple's profile. HEIC was made with pillow_heif. Metadata is made up (TestCam, "Test Author", GPS 0.123456/0.654321).
- **Constraints kept:**
  - guest profiles only, no sign-in;
  - stopped at the Quick Buy email field and at Stripe;
  - no card, no ad clicks, no API/MCP testing, no site/repo changes;
  - Stripe session, OAuth params and device IDs are redacted.
- **Severity rules:** OWNER-DECISIONS.md (results and Copy count as uses; per-load charging is P1; preview at 0 uses is a question).
- **How to read the package:** start with REPORT.md, then PRIORITIES.md. Use REPRODUCE.md for commands, and findings/ for one page per issue. Raw results are in evidence/json, screenshots in evidence/cases, analysis outputs in evidence/analysis, and the matrix in evidence/matrix.
- **Caveats:**
  - Firefox colour result is from Playwright's Firefox build.
  - WebKit is WebKit-on-Linux, so HEIC on real iPhone Safari may differ.
  - The guest counter is sometimes pooled (Q2), so fresh 0/10 profiles were found by retrying.
