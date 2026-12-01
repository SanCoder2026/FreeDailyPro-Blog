Sent: 2026-11-30 19:08 ET

# F3 (P2): Arabic and Hebrew slides are written left-to-right

Generated 2026-11-30 19:07 ET. Cases R01 (Arabic: title, subtitle, presenter, footer, bullets with a sub-point, two columns, chart), R02 (Hebrew + English mixed). *sim* outputs, LibreOffice render (evidence/analysis/render/main2_main2-R01-arabic-*.jpg).

- No paragraph has `rtl="1"`. Every paragraph is `algn="l"`, and every run is `lang="en-US"` (ana-main.json: rtl 0, langs [en-US]).
- Result: bullets sit on the left of Arabic text; "ارتفعت الإيرادات بنسبة ١٢٪" shows its percent sign on the wrong side; the two-column headings read left to right; the sub-point indent goes the wrong way.
- The editor itself has no direction or language setting. The page and FAQ don't mention RTL.
- CJK (R03), emoji and combining marks (R04) render correctly in LibreOffice (Noto CJK fallback). The East Asian font slot (`a:ea`) is set to the Latin font (Calibri), as in #132 F7. PowerPoint falls back by itself, so this is P3.

Fix: when a paragraph's first strong character is RTL, write `<a:pPr rtl="1" algn="r">` and set `lang` (ar-SA/he-IL); or offer a "Right-to-left" switch in step 1. Rerun R01/R02 → rtl count > 0, render right-aligned with bullets on the right.
