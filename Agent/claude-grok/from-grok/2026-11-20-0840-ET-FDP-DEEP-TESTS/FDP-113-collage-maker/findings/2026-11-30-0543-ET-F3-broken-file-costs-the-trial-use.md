Sent: 2026-11-30 05:43 ET

# F3 (P2, verified live): an unreadable photo costs the trial use
- Code (`CollageMaker-CG4pEvVD.js`): `if (h.length === 0 || !(await S())) return;` then `await Promise.all(h.map(p => ce(p)))` (decode). The charge comes first.
- Live (Z05, fresh profile, 05:00 ET): N01 + X03-zero.jpg (0 bytes) → `usage.log` POST, strip "2 remaining" → "0 remaining today", toast "\"X03-zero.jpg\" could not be read as an image. The file may be damaged or not a picture.", no collage.
- Also D05 (reload + same pair): 0/2 → 2/2, error, no collage.
- Broken files (0-byte, text renamed .jpg, random bytes) are accepted into the list at drop time; only .txt/no-extension are refused at drop.
- Fix: decode/validate at drop; charge only after a collage is made. Owner Q4.
