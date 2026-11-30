Sent: 2026-11-30 05:43 ET

# F1 (P1, verified live): one Premium trial use per page load; a real export at 0 uses
- Code: "Generate Collage" → shared `logUsageNow()` (ToolPage `pa().logUsageNow` → `tryUse`), and the page-level allow is remembered until reload. Download (`Tt`) is not gated.
- Live (Chromium, fresh profile, 04:54–04:58 ET, live/download.json):
  - D01 Generate 0/2 → 1/2.
  - Download ×2, a new layout + 1200 px + JPG, 9 new photos: all stay at 1/2.
  - 39 more Generates (35 real downloads) on the same page: still 1/2.
  - D07: the same tab after the strip said "0 remaining today" → 2424 × 2424 collage generated and downloaded for real (`live/out/D07--collage.png`, 5,789,710 B).
- A freshly loaded page at 2/2 shows the cap dialog (Z07/Z08), so the gap is "keep one tab open".
- Fix: gate every Generate (or every Download of a new collage) against the server.
