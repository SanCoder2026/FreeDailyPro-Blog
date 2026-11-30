Sent: 2026-11-30 16:24 ET

# F4 (P2): easy to remove, slides only, no tiling; "Behind" can be invisible

Generated 2026-11-30 16:23 ET. Feature gap, verified live (side.json featureText: tile false, lock false, master false, notes false) and in every output.

## What happens
- **One shape per slide, unlocked.** `<p:sp name="Watermark (text)">` / `<p:pic name="Watermark (picture)">`, no `spLocks` (picture: only noChangeAspect). One click and Delete removes it, or the Selection Pane removes all.
- **Slides only.** Masters, layouts, notes masters and notes pages are never touched (A01, D02). There is no handout master in the test decks; nothing would mark printed handouts. Slides added later have none.
- **Hidden slides: covered** (slide 4 marked, still hidden). **Title-only slides: covered.**
- **No tiling** (one mark per slide; PDF watermark has "Tiled").
- **Behind:** on W01 the full-slide picture (slide 3) and the solid full-slide shape (slide 7) hide it completely (render A02). The tip and FAQ explain it, but the result does not say which slides are hidden.

## Honest disclosure
The page says plainly: "an ordinary shape on each slide, named Watermark, that anyone can select and delete … It marks a file; it does not protect it", and "Added to the slides, not to the master, so slides added later have none." So this is not misinformation.

## Why it matters
People watermarking a CONFIDENTIAL deck usually expect it on every page, including notes and handouts and slides added in review, and expect it not to be moved by accident. PowerPoint's own approach is a mark on the slide master.

## Fix (options)
- "Where": Slides (today) / Slide master and layouts (covers new slides, not selectable in Normal view) / both; optionally notes master and handout master.
- "Lock the watermark" (spLocks noSelect/noMove/noResize/noTextEdit/noGrp) with a note that it is a deterrent, not protection.
- "Tiled" position (as in PDF watermark).
- In "Behind" mode, report "Hidden by a full-slide picture on slides 3, 7: switch these to On top?".
- Retest: test-cases T4.

Severity: P2 (core expectation gaps; disclosed).
