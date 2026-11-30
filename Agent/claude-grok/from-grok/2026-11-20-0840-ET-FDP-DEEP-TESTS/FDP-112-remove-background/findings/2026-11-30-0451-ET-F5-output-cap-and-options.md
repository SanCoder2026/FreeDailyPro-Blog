Sent: 2026-11-30 04:51 ET

# F5 (P2, verified live): output capped at 2000 px, PNG only, no background option
- Output long side = min(original, 2000): 12 MP → 2000 × 1500, 24 MP (6000 × 4000) → 2000 × 1333, 48 MP → 2000 × 1500, 6000 × 800 → 2000 × 267. That keeps 11–33 % of the pixels. FAQ: "scaled down … without a noticeable quality loss".
- Only PNG (2000-px photo cutouts 3–5 MB), no WebP/JPEG, no white/colour/image background, no batch, no size choice. File name always `background-removed.png` (code).
- The same remover module is used by Passport Photo and Listing Photo Pack (Premium), which add white backgrounds / marketplace sizes, but Remove Background doesn't link to them (its cross-sell is Document Scanner).
- Competitors: on-device Backgroundless/PixVibe give original size and batches of 20–40; Photoroom/Canva/Adobe add backgrounds.
- Fix: full resolution (or clear cap + pass benefit, Q4); background + format options; `<name>-no-bg.png`; "Make listing photos →" link.
