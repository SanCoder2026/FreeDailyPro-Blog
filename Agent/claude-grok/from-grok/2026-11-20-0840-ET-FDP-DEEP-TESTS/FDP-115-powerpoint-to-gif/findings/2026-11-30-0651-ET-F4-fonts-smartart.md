Sent: 2026-11-30 06:51 ET

# F4 (P2): fonts depend on the device; SmartArt picture fill drawn black

- G01 slide 1 (8 fonts): Calibri/Arial/Times/Courier fine. Georgia, Comic Sans MS, Segoe UI and Wingdings are not on the test machine: Chromium draws them in a Times-like serif; Firefox/WebKit pick closer substitutes (analysis/W01-fonts-engines.png). A Windows user will see the real fonts, a phone user mostly not; the same deck gives different GIFs.
- Suggest: map common Office fonts to bundled metric-compatible web fonts (Carlito for Calibri, Caladea for Cambria, Liberation, Noto) and use a sans fallback.
- CJK, RTL and emoji: correct.
- G03 SmartArt (Apache POI sample): shapes, gradient and text drawn; the picture-filled circle is solid black (analysis/cmp-W04-smartart.png). The pro tip says "Animations, transitions, SmartArt and embedded video are not in the result": wrong for SmartArt.
