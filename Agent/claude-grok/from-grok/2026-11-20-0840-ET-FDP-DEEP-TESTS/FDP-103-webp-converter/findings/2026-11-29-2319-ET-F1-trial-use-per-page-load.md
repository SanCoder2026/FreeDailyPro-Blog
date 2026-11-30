Sent: 2026-11-29 23:19 ET

# F1 (P1, v2: was P2) One trial use covers every download on a page

- **Steps:** fresh guest at 0/10 → drop J01 → Convert → Download (1/10). Then New → P07 → Convert → Download, and repeat with P01, J06, W01 (to JPG/PNG) and B01.
- **Seen:** 6 downloads of 6 different files, and the counter stays at 1/10. After a reload the server also says "9 remaining". The next download after the reload goes to 2/10.
- **Also:** a quality change + re-convert + download (D03), New → W01 → PNG (D04) and → JPG (D05) are all uncharged.
- **Expected (owner rule; heic-to-jpg #102 does this):** 1 use per new result downloaded or copied; the same result again is free.
- **Not P1:** loading the page charges nothing (D07: reload ×3 stays at 1/10; D06: convert-only is free).
- **Evidence:** json/leak-lk.json, json/download-1.json, cases/L01-lk.png.
