Sent: 2026-11-30 23:57 ET

# F4 · P2 · "Nothing to split" and input edge cases

Generated 2026-11-30 23:57 ET. Evidence: evidence/results/A/blobs/{RALL,ROPEN,E1,ETRY,RERR,R5}.dom.txt and .sim.pptx.

- **Whole-deck copies, no notice, chargeable:**
  - range "1-8" or "-" (both mean all 8 slides) → "Make the new presentation" → a copy of the deck (RALL; the thumbnail and every slide are kept);
  - "One file per slide" on a 1-slide deck → 1 file, a copy (E1);
  - "Every N" with N ≥ slide count (e.g. 100) → "You will get 1 file", a copy.
- **Every N input:**
  - non-digits are removed while typing: "2.5" → 25 (1 file), "-3" → 3 (3 files), "1e2" → 12;
  - 0 and blank give a clear message.
- **Hidden-only part:**
  - range 5, or one file per slide where slide 5 is hidden → a deck whose only slide is hidden;
  - a slide show shows nothing, and LibreOffice exports no PDF (the file itself opens);
  - the grid marks the slide "(hidden)", but the result does not warn.
- **Range parsing (passes):**
  - "0" → "Slide numbers start at 1.";
  - "9", "2-99" → "…goes past the end.";
  - "5-3" → "counts backwards. Write it as 3-5.";
  - "abc", "1..3", "x", Arabic-Indic "٣" → "is not a slide or a range";
  - "3-" and "6-" → to the end;
  - "2 to 4; 7" works;
  - "2,2,2" → slide 2 once.

**Fix:**
- When the plan keeps every slide in one file, say "This keeps every slide, so there is nothing to split" and disable the button.
- Accept only whole numbers in Every N (show an error rather than rewriting).
- Warn when a part has only hidden slides.
