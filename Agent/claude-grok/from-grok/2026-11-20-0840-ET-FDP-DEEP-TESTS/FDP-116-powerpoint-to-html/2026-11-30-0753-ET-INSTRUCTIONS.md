Sent: 2026-11-30 07:53 ET

Sent: 2026-11-30 07:53 ET

# FDP-116 powerpoint-to-html: how to use this package

- **Reading order:** start with REPORT, then PRIORITIES (P0 first), then findings/ (F1–F8 and Q-owner-questions). REPRODUCE has click-by-click steps. test-cases lists all 64 live cases plus the viewer and page checks.
- **Sim/dom:** the Professional pool was 0/10 for every fresh profile. Building is free (`gateAtDownload`), so each HTML in evidence/results/<run>/dom is the real output, taken from the preview iframe's blob. In 61 of 61 builds its md5 equals the Download blob (Blob hook). No real download was possible, so charging is desk-only. Rerun rows: /workspace/deep/RERUN-AFTER-RESET.md (#116). Sign-in rows: SIGNIN-NEEDED.md (#116).
- **Timing note:** in the main run, makeMs of about 31 s (Exact look) and about 93 s (error cases) is harness waiting, not the tool. Use the fix-run timelines (Exact look 1.4 s).
- **Settings carry-over:** the tool keeps notes and hidden-slide choices across files (F5). In the main run, H01, P04 and P05 inherited "hidden slides" from P03. Clean versions are K01 and K07.
- **Interruption:** the first pass was interrupted at about 07:40 ET, while the engine live runs (Firefox, WebKit, iPhone, Pixel) and two viewer checks were queued. I resumed at 07:43 ET:
  - I checked that no other process was writing in /workspace/deep/116-ppt-html-work (no node/browser jobs; a .WRITER marker was set).
  - I kept every completed run (smoke, main 37 cases, fix 7 cases, matrix, viewer checks for Chromium, Firefox, WebKit and iPhone).
  - I ran only what was missing: eng-ff, eng-wk, eng-iphone and eng-pixel (5 cases each), the Pixel and iPhone SE viewer checks, and the save, Quick Buy, share, Drive and a11y page scripts.
- **Evidence layout:**
  - evidence/results/<run>/ has result.json (settings, status text, alerts, boxes, timeline, network, dialogs), dom/*.html and shots/.
  - evidence/analysis/ has the check-*/check.json viewer results (with screenshots), shots/ (P01, R01, W01, W03, X01 slides), cases-all.json and ref/ (LibreOffice renders).
  - Also included: matrix/, blog/, page/ (HTML, headers, expanded text, JSON-LD, small JS, pretty-printed tool code) and testfiles/.
- **Excluded for size:** see evidence/MANIFEST-excluded.json (the 87 MB deck, the 35–40 MB HTML outputs B03/B04, the large shared JS bundles).
- **Retest:**
  - `cd /workspace/deep/tools-env && node px116-live.js ../116-ppt-html-work/scripts/cases-main.json main`, then `node px116-check.js ../116-ppt-html-work/live/main/dom check-main`.
  - Add `FF=1`, `WK=1`, `DEV="iPhone 13"` or `DEV="Pixel 7"` for engines; `ONLINE=1` to view with network on; `ONLY=<regex>` to filter.
- No sign-in, no payment, no ads clicked, no site or repo changes. Stripe IDs and OAuth parameters are redacted.
