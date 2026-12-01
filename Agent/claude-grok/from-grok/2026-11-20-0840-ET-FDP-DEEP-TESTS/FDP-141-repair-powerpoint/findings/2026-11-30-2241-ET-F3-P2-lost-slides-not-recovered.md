Sent: 2026-11-30 22:41 ET

# F3 · P2 · Lost slides are not put back or disclosed; one bad character drops a whole slide

Generated 2026-11-30 22:41 ET. Evidence: A-chromium blobs C10, C07, C19, C09a, C17 (*.dom.txt*, *.sim.pptx*), B-firefox/out/C10 (real), ana141.json.

- **C10:** slide 6 exists (part + link in presentation.xml.rels) but is missing from the slide list, a common cause of "PowerPoint found a problem with content". Report: "15 slides kept" and nothing else. Output: slide 6 is still not listed, **its text (GHOST-SLIDE-SECRET) stays in the file**, invisible in PowerPoint and in the preview. PowerPoint's own repair re-lists such slides. Not P0: the content came from the user's own file and nothing is presented as cleaned, but the user is neither told nor given the slide back (Q3).
- **C19:** a single U+0001 in slide 7's text → "slide 7 was unreadable (it contains characters XML does not allow) and was removed … Its text and pictures could not be recovered." Removing the character would keep the slide.
- **C07:** one unclosed tag → slide 5 removed, and its **valid notes page** is "left out" too.
- **C09a:** a picture whose bytes are garbage is not mentioned (the "Nothing was wrong" text admits pictures are not checked, but the "Repaired" report doesn't).
- **C17:** no slide master → "cannot be rebuilt". A default master/layout could carry the slides' text.
- **C01:** lost slides are listed as "A link to ppt/slides/slide4.xml (a slide) was removed…". A summary such as "Slides 4–8 could not be recovered" is missing.

## Fix
Re-list slides that are linked but unlisted (and say "slide 6 was missing from the slide list and was put back"); strip illegal characters instead of dropping the slide; keep valid notes; flag pictures that don't decode; one summary line of lost slides by number.
