Sent: 2026-11-30 17:48 ET

# F4 (P1, verified live): the Premium pool is separate, but it answers inconsistently and lets fresh profiles through

Generated 2026-11-30 17:47 ET. Logs: evidence/json/pool.json, pools.json, charge*.json, matrix-summary.txt.

**Separate pools: yes.** One fresh Chromium profile at 17:36–17:37 ET (pools.json):
- Images to PowerPoint and Word to PowerPoint (Professional): "Trial: 10 uses/day · 0 remaining today", `tier:"professional", usageToday:10, limit:10`, scope `dev:…`.
- Photo Slideshow Maker and Collage Maker (Premium): "Trial: 2 uses/day · 2 remaining today", `tier:"premium", usageToday:0, limit:2`, scope `dev:…:premium`.
- So the Professional pool at 0 does not block Premium; the Premium pool is shared by all Premium Applications (dialog says so too).

**But the Premium pool flips between "spent" and "fresh" (6 of 36 fresh profiles showed "2 remaining"):**
- Every other profile in this session started at "0 remaining" (`usageToday:2`), including the first probe at 16:58 ET, before this test used anything.
- Pool probe (17:21–17:24 ET, 6 fresh profiles, 15 s apart): #0–#1 blocked, **#2 Firefox allowed 0/2 → real Download** (slideshow.pptx, 22,756 B), #3–#5 blocked.
- Matrix (17:26–17:32 ET, 16 fresh contexts): **3 showed "2 remaining today"** (iPhone SE WebKit, de-DE, fr-FR), 13 showed 0.
- pools.json 17:37 ET: 2 remaining. charge-try1 17:38–17:40 ET: 8 fresh profiles, all 0.
- charge-try2.json 17:40–17:42 ET: profile #4 (WebKit) loaded with **"2 remaining today"**; the very next load in the same profile (to add photos) got `allowed:false, usageToday:2`, and all five Downloads (same page, new transition, new photo, two reloads) showed the cap dialog. So the strip can promise 2 uses the user does not have.
- Same as Collage Maker #113 F2.

**What one real download did (probe #2, Firefox):** strip "2 remaining" → Download handed over the file (no dialog) → `usage.log` success → `usage.check` came back `allowed:false, usageToday:2` and the strip said **"0 remaining today" after one download**. Either one download cost both uses, or the profile was briefly let through a pool that was already spent. Either way the user sees "2 remaining" → 1 download → "0 remaining".

**Real vs *sim*:** the real file equals the *sim* Blob of the same input (A09) in every part except docProps/core.xml timestamps.

**Charging model (code):** the drop zone is `gateAtDownload`; building and preview are free; Download, Save to Google Drive and Save to my cloud storage are gated. A full per-step charging run (same page download twice, new photo, reload) could not be done (no profile stayed allowed): rerun row in RERUN-AFTER-RESET.md.

**Fix / Q2:** decide per device, per network or per account; make `usage.check` deterministic; count one use per Download (show "1 of 2 used").
