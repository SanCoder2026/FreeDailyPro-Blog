Sent: 2026-11-30 17:48 ET

# F7 (P2/P3): captions, title and timing

Generated 2026-11-30 17:47 ET.

- **Long captions are not limited (P2):** a 2,000-character caption is accepted and printed over the photo, past the slide edge (B01 slide 5, key-slides-1.jpg bottom left). No max length, no shrink-to-fit.
- **CJK shows as boxes in LibreOffice (P2):** pptxgenjs writes `<a:ea typeface="Calibri"/>` and `<a:cs typeface="Calibri"/>`, so LibreOffice (Calibri → Carlito, no CJK glyphs) draws Japanese/Chinese/Korean captions and the 東京 in the title as empty boxes (B01 slide 3 and title). A python-pptx control deck with the same text and only the Latin font set to Calibri renders it with Noto Sans CJK on this box (analysis/cjk-control). Desktop PowerPoint usually falls back; Google Slides untested (sign-in). Fix: leave ea/cs unset or use a CJK-capable font when the text needs it.
- **RTL (P3):** Arabic/Hebrew captions render correctly but there is no RTL paragraph setting (centered text, so it looks fine).
- **Seconds field (P3):** "2,5" (comma decimal: de, fr, pt, id…) and "1e3" are refused with "The seconds per slide must be between 0 and 600", which is not the problem. 0.04 s is accepted → 40 ms per slide. 2.5 s → advTm 2500 (PowerPoint OK; LibreOffice rounds to 2 s).
- **Title slide uses the same seconds as the photos** (`titleSeconds` exists in code but has no field).
- **Empty title:** becomes "Slideshow" (B12). OK.
- **Escaping:** & < > " ' and `</a:t>` injection attempts are escaped correctly (B01; PASS). Control characters: F3.
