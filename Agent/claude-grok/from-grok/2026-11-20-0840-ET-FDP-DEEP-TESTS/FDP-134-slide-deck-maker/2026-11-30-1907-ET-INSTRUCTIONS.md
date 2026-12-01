Sent: 2026-11-30 19:08 ET

# How to use this package (FDP-134 Presentation Maker / slide-deck-maker)

Generated 2026-11-30 19:07 ET.

1. **Reading order:** PRIORITIES.md, then **findings/F1 (P1, privacy)**, F2 (P1, Premium pool, charging, Drive), F7 (what it is, shared engines, known-issue retest), REPORT.md (22 checks, case matrix), F3–F6, F8, F9 (merge/duplication) and Q-owner-questions.md.
2. ***sim* outputs:** decks in evidence/results/<run>/blobs were captured from the Blob the page builds (the bytes Download hands over), because the Premium pool showed 0 until the 7 PM ET reset. Real downloads are in evidence/results/<run>/out (wk, real-a, real-b, real-c) and evidence/results/pool-a-out, pool-b-out; the 5 with a *sim* twin are byte-identical. Rerun rows: RERUN-AFTER-RESET.md / SIGNIN-NEEDED.md.
3. **Device runs:** iPhone 13 used WebKit with device emulation; Pixel 7 used Chromium emulation; the matrix (evidence/matrix) used WebKit for iPhone/iPad.
4. **Evidence:**
   - evidence/results/<run>/: result.json (requests and POST sizes, step texts, warnings, alerts, dialogs, usage answers), shots (step 2, step 3, dialog), blobs, out.
   - evidence/analysis: ana-*.json/.txt (XML/control characters, stored entries, python-pptx, links, docProps, exiftool per picture, alt text, notes, RTL/lang, charts), lo-open-all.txt, render/ (LibreOffice pages).
   - evidence/json: pool-a/pool-b.json, extra.json (Drive, axe, reload, keyboard), side.json, picerr.json, logs.
   - evidence/page: expanded FAQ/guide text, JSON-LD, links, UI map, related-tools map and the JS modules.
   - evidence/blog, evidence/matrix, evidence/testfiles (≤ 500 KB; larger pictures come from the #132 package via scripts/make134.py).
5. **Test data:** SECRET-* values are fake; GPS is a public landmark. Device IDs, Stripe IDs and UUIDs are redacted.
6. **Run notes:** the first look/layout run (LK cases in main1) clicked the wrong option buttons (the page's "Add to favorites" button also has aria-pressed). It was fixed and rerun as "lk"; the main1 LK blobs are kept but not used. The pool reset at 7 PM ET happened during pool-b, which is why profiles #6–#8 show 2 remaining.
