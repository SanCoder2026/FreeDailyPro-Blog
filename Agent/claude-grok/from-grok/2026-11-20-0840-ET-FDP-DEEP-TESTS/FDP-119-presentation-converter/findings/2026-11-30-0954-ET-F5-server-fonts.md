Sent: 2026-11-30 09:54 ET

# F5 (P1, live) Server fonts: Korean and emoji turn into boxes; Calibri is replaced by a wider font

Generated 2026-11-30 09:54 ET.

G01 → PDF on the server vs the same LibreOffice 25.2.3.2 on a normal desktop font set (analysis/G01-slide2-server-top-local-bottom.png, G01-slide1-server-left-local-right.png, G01-slide3…):
- Korean line "한국어: 다람쥐 헌 쳇바퀴에 타고파" → all tofu boxes. Emoji 🎉🚀✅👍🏽 → boxes.
- Japanese and Chinese render (DroidSansFallback), Arabic/Hebrew render correctly (RTL OK).
- Fonts embedded on the server: DejaVuSans, DejaVuSerif, LiberationSans/Serif/Mono, Z003, DroidSansFallback. No Carlito (metric-compatible Calibri) → Calibri text becomes DejaVu Sans (wider, can wrap differently); Comic Sans becomes Z003 script.
- Affects PDF outputs and every PDF preview; .pptx/.odp/.ppt keep the font names so they look right on the user's machine.

Fix: install fonts-crosextra-carlito, fonts-crosextra-caladea, fonts-noto-cjk (KR), fonts-noto-color-emoji on the converter host.
