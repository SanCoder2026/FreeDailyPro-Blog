Sent: 2026-11-30 19:57 ET

# F3 (P1): trial pool refuses fresh profiles; cap dialog wording

**Evidence (live/*/log.json usage answers; deviceId redacted):**
- 19:35 ET probe (fresh Chromium): `allowed:false, usageToday:10` before any use, and the strip read "0 remaining today".
- 19:41 ET, the first A01 Chromium run: `allowed:true, usageToday:0`, so **one real download** went through (text .txt, 834 B), then `usageToday:1`.
- 19:44–19:52 ET: **every** later fresh profile (A01 on 3 engines, B01, 8 format runs, R1–R3, side) was refused: `allowed:false, usageToday:10` from the first check. All those outputs are therefore *sim*/*dom* (rerun rows added).
- The cap dialog then says "You've used today's 10 trial uses (shared by all Professional Tools)" to profiles that used none. It also still says "Either pass removes the 'Created with FreeDailyPro.com' mark from your PDFs and images". This tool adds no mark.
- **Saving at 0 uses:** Save to Google Drive shows the cap dialog (gated like Download, good). Save to my cloud storage shows the "$4.99 per month, sign in first" dialog.

This is the same pattern as #135 F2: the network (IP) count and the device count look mixed. Owner question Q2 (#135) still stands.
**Fix:** one honest count per visitor. If a network limit exists, say so in plain words. Show only tool-relevant pass benefits in the dialog.
