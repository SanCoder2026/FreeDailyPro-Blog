Sent: 2026-11-30 16:24 ET

# F2 (P2): "Remove watermarks" deletes the user's own shapes named "Watermark"

Generated 2026-11-30 16:23 ET. *sim* outputs.

## What happens
- W01 slide 6 has the user's own oval, named "Watermark", with the text "Company seal (user shape)". It was not made by this tool.
- **D01:** Remove on the untouched W01 → "Removed 1 watermark." The Company seal is gone.
- **X03:** Remove on the A01 output → "Removed 8 watermarks." = 7 DRAFT marks + the Company seal (render: slide 6 has no seal).
- **Adding (A01 and every add case):** "Watermark added to 7 slides. 1 slide already had one from this tool and now has two." The "one from this tool" is the user's shape.
- The page says: "Remove watermarks takes off the watermarks made by this tool. Watermarks made by other programs, or placed on the slide master, are not touched." The "No watermarks made by this tool were found" message repeats it.

## Why
pptxWatermark (pretty line 108) removes every `<p:sp>`/`<p:pic>` whose name is exactly "Watermark", "Watermark (text)" or "Watermark (picture)". "Watermark" is a name people and other add-ins give their own shapes. This tool always writes "Watermark (text)"/"Watermark (picture)" and the decorative flag, so it does not need to match the bare name.

## Why it matters
Remove is used on the final deck just before it goes out. Losing a seal, a logo or a stamp the user placed themselves is silent data loss, and the page promised it would not happen.

## Fix
- Match only shapes this tool writes: the "(text)"/"(picture)" names plus a tool marker (for example `descr="FreeDailyPro watermark"` or a custom `<p:custDataLst>` tag). Count "already had one" the same way.
- Optionally list "shapes named Watermark from other sources: N, not removed" with a checkbox to include them.
- Retest: test-cases T2.

Severity: P2 (silent loss of user content that the page says is safe).
