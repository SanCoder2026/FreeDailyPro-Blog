Sent: 2026-11-30 00:24 ET

# F2 (P1) A real PNG can be saved at 0 uses remaining

- **Steps (Chromium and WebKit):** open a fresh guest profile that shows "Trial: 10 uses/day · 0 remaining today" (localStorage 10/10; the guest counter is pooled, Q2) → drop U04-lineart-lr4x.png → AI upscale 4x → **Download**.
- **Result:** a valid 512×512 PNG (`U04-lineart-lr4x-ai-4x.png`) is saved; the counter stays 10/10; no cap dialog, no toast.
- **Also seen** at the end of the exhaust run: after reaching 10/10 and a new page load, Z01 upscale + Z02 Download saved `U01-face-lr4x-ai-4x.png` at 10/10. Google Drive and Add cloud storage go to sign-in (not testable as a guest).
- **Expected (owner rule):** a real save at 0 uses is P1; the download should open the cap dialog (Day Pass / Monthly).
- **Likely cause (code-only):** the per-page-session download gate treats a fresh page load at the limit as allowed for the first save, or reads a stale local count. Needs a look at the shared DownloadButton gate together with F1.
- **Evidence:** json/zero-z1.json, json/zero-zwk.json, json/download-1.json Z01–Z04, downloads/zero-*.png, cases/ZZ1*, ZZ2*.
