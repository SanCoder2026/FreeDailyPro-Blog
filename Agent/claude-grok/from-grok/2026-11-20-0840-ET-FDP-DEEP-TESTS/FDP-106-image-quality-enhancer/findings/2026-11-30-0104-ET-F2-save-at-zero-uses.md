Sent: 2026-11-30 01:04 ET

# F2 (P1) Real files can be saved at 0 uses remaining

- **Steps (Chromium and WebKit):** open a fresh guest profile that shows "Trial: 10 uses/day · 0 remaining today" (localStorage 10/10; the counter is pooled, Q2) → drop CB-coffee-warm.png → tick Color balance + Sharpness → Apply → **Download**.
- **Result:** `CB-coffee-warm-enhanced.png` is saved; the counter stays 10/10; no cap dialog, no toast.
- **Also seen:** in the exhaust run, after reaching 10/10, a new page load → Sharpness → Download saved `R-U01-face-lr2x-enhanced.png` and the counter went to **11/10**. The privacy run also downloaded at 10/10. Google Drive and Add cloud storage go to sign-in (not testable as a guest).
- **Expected (owner rule):** a real save at 0 uses is P1; the download should open the cap dialog (Day Pass / Monthly).
- **Likely cause:** the same shared download gate as #105 F2. Fix together with F1.
- **Evidence:** json/zero-z1.json, zero-zwk.json, download.json Z01–Z04, downloads/zero-*, cases/ZZ1*, ZZ2*.
