Sent: 2026-12-01 10:02 ET

# Instructions (FDP-159)

- Read REPORT.md (22 checks near the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest (pool state per row in REPORT); `window.print` is only wrapped to count calls;
  - **dom/print** = on-page preview values and the page's own print stylesheet rendered by Chromium without pressing the button (the Ctrl+P path);
  - **sim-module** = not used (no builder code); **seeded** = not used (nothing stored).
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the email prompt.
