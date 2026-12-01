Sent: 2026-11-30 20:27 ET

# F3 (P1): trial pool state, charging and the cap dialog

**Pool state first:**
- 19:57 ET probe (fresh Chromium): `allowed:false, usageToday:10` and the strip read "0 remaining today".
- 20:03 ET, the C01 Chromium profile: `allowed:true, usageToday:0` ("10 remaining today"). It made **9 real downloads**, 1 use each, each a different edited file. The strip went 9, 8 … 3, 2, and then the 9th download jumped the server count **from 8 to 10** ("0 remaining today"). The visitor lost one use.
- 20:07–20:19 ET: every later fresh profile (S01, B01, C01 Firefox/WebKit, X01, 8 format runs, side flows) was refused (`allowed:false, usageToday:10`) from its first check. Those outputs are therefore *sim*/*dom* (rerun rows).

**Charging:** the strip counts per Download. Typing and the Before/After preview are not charged (good). "Download with 23 replacements" names what you pay for (good).
**At 0 uses:**
- "Download with N replacements" opens the cap dialog.
- **Save to Google Drive also opens the cap dialog** (gated; good).
- "Save to my cloud storage" opens the "$4.99 per month, sign in first" dialog.

The dialog says "You've used today's 10 trial uses" to fresh profiles that used none. It still promises to remove the "Created with FreeDailyPro.com" mark "from your PDFs and images", but this tool adds no mark.

Same pattern as #135 F2 / #136 F3. **Fix:** one honest count per visitor and no 2-step jumps. If there is a network limit, explain it. Drop the mark sentence from the dialog when the tool adds no mark (Q3).
