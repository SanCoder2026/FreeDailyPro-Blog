Sent: 2026-11-30 10:14 ET

# F4 (recheck, sim/live) Saving at 0 uses, charging, uploads

Generated 2026-11-30 10:14 ET.

- **Pool:** 0 all session. Every fresh guest profile showed "0 remaining today"; the pool is server-side, per device. Charging could not be tested live; rerun rows were added.
- **At 0 uses:**
  - "Download the report (CSV)" and "Download the file with N fixes" both open the cap dialog (WE VALUE YOUR USAGE). Save to Google Drive does too. "Save to my cloud storage" opens the $4.99 sign-in dialog.
  - Nothing could be saved by a normal click.
- **But the whole report is on screen at 0 uses**, with every issue, its WCAG reference and the how-to-fix text. It can be selected, copied or printed (Ctrl+P). The CSV adds nothing beyond severity and shape columns.
  - The owner policy says copy and results count as a use. This tool shows results before any use is taken (gateAtDownload). Question for Santosh: is the on-screen report meant to be free?
- **Charging from code:** the shared DownloadButton. In #119 it was live: one use per new result's Download on the same page load. Here the CSV and the fixed file are two separate Download buttons, which may mean 2 uses per deck (rerun row).
- **Uploads:**
  - A .pptx is never uploaded. The only POSTs were funnel.hit and insight.hit telemetry (79–162 bytes; contents are paywall_view / paywall_place / dwell / engaged / paywall_close, with no file data).
  - .ppt (F01) and .odp (F02) are sent to `presentation.convert` (706 KB / 50 KB) and converted. This is disclosed on the page.
- **Damaged and password files:** C01 empty, C02 truncated and **C04 password-protected** all show "This is not a .pptx file. It may be damaged, or another kind of file renamed to .pptx." The password message, fixed in #119's converter, is still wrong here (P2).
