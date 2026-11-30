Sent: 2026-11-30 14:47 ET

# F2 (P2/P3): partly flat slides, hard-coded colours, Office default accents and odd theme slots

Generated 2026-11-30 14:47 ET. Source: scripts/ana127.py → evidence/analysis/ana-main.txt and ana-main.json (all 8 .pptx and 8 .potx; *sim*).

**What is good**
- There are real masters and layouts, each with placeholders:
  - CONTENT: TITLE, BODY and SLIDE_NUMBER;
  - TITLEONLY: TITLE and SLIDE_NUMBER;
  - COVER: TITLE and BODY;
  - SECTION: TITLE and BODY.
- Every slide's title is a real title placeholder, so Outline view and the accessibility checker see the titles.
- The theme carries a per-template name and dk/lt/accent1 colours. Theme fonts are Calibri, Arial or Georgia.

**Problems**
1. **Flat content (P2):** 20 of the 65 slides put their content in free text boxes on the Title Only layout. These are the numbers slides ("$0B / Total market"), the two-column slides ("Plan / Actual", "Customers / Costs") and statement slides.
   - That text is not in the outline.
   - It does not reflow when the layout changes.
   - "Reset slide" does not restore it.
   - There are no Two Content, Comparison or Big Number layouts that would hold it.
2. **An empty layout (P3):** the "DEFAULT" layout has no placeholders. In PowerPoint it shows as a blank, unnamed choice under New Slide.
3. **Hard-coded colours (P2):**
   - 31–57 `srgbClr` values per deck in the slides and 18–20 in the layouts, against 20 `schemeClr`.
   - 29–47 runs per deck have a hard-coded typeface.
   - So **Design → Variants → Colors/Fonts**, or the site's own **PowerPoint Template and Theme Maker**, only partly recolours or refonts a deck made here. The text boxes, bars and numbers keep the old colour.
4. **Office default accents (P3):** accent2–accent6 are the Office 2013 defaults in every template (ED7D31 orange, A5A5A5, FFC000, 5B9BD5, 70AD47).
   - A chart, SmartArt or table that the user adds gets orange and grey that do not belong to the template's look. For example, the teal Startup pitch gets an orange second series.
5. **Theme slots swapped or duplicated (P3):**
   - The two Dark templates put the light text colour in dk1 (E5E7EB) and the dark background in lt1 (111827), instead of keeping dk1 dark and mapping bg1→dk1 in clrMap.
     - The deck looks right.
     - But PowerPoint's "Text/Background – Dark 1" swatch is light grey.
     - Pasted slides and charts from normal decks invert.
   - Project kickoff and Sales/Lesson set lt2 to the same dark colour as dk2 (0B3C5D; 7C2D12). So "Light 2" is not light.

**Fix**
- Add Two Content, Comparison and Big Number layouts with placeholders, and use them instead of free boxes. Drop the empty DEFAULT layout.
- Write `schemeClr` (accent1, tx1, bg2…) and `+mj-lt`/`+mn-lt` fonts instead of fixed values.
- Set accents 2–6 to a palette that matches each look.
- For dark looks, keep dk1 dark and use a clrMap.
