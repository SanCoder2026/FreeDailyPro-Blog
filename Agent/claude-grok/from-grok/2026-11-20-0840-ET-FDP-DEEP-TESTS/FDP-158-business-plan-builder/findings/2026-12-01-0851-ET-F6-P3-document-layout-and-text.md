Sent: 2026-12-01 08:52 ET

# F6 · P3 · Document layout and text · 2026-12-01 08:51 ET

- **Mark vs page number (header/footer collision reproduced):** on every real PDF page the "Created with FreeDailyPro.com" badge (bottom right, box ≈ [472,762,590,773] pt) sits right under "Page x of y" and covers the bottom of the page-number text (see analysis/real-p4-bottom.png). Placement fix: move the page number left or up when the mark is stamped.
- **Long business name:** a 120-character name runs off the page and into "Page x of y" in the footer.
- **Non-Latin text** (Japanese, Arabic, Hindi, emoji) is drawn correctly but as images, so it cannot be selected, searched or read by screen readers.
- **File names** drop accents and non-Latin letters: "Zelda Marker 株式会社 Café" → `zelda-marker-caf-business-plan.pdf`; a Japanese-only name → `business-business-plan.pdf`.
- **Yen and similar** currencies print ".00".
- **"Cash dips below zero in month 0"**: month 0 is the start-up spend; say "at start-up".
- PDF title metadata is empty.
