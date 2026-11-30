Sent: 2026-11-30 15:47 ET

# F1 (P1, privacy, goes first): "Remove … the author's name" is ignored when "None (layouts only)" is chosen

Generated 2026-11-30 15:47 ET. *sim* outputs (the Blob the page builds; the trial pool was 0, so Download was gated).

## What happens
- The page offers "Slides to keep: None (layouts only)" for "stripping a deck down to its layouts" and "a clean starting point".
- The box "Remove speaker notes, comments and the author's name from the kept slides" stays enabled and can be ticked in that mode.
- With None + the box ticked, the output still carries every name the box promises to remove:

| case | input | slides kept | box | author / last modified by | company | comment authors (names, user IDs) |
|---|---|---|---|---|---|---|
| A05 | T01 | none | ticked | **SECRET-AUTHOR-129 / SECRET-LASTMOD-129** | **SECRET-COMPANY-129** | n/a |
| B05 | K01 (#122) | none | ticked | **SECRET-AUTHOR-122 / SECRET-LASTMOD-122** | **SECRET-COMPANY-122** | **ppt/commentAuthors.xml (SECRET-COMMENTER-122, SECRET-USERID-122), ppt/authors.xml (SECRET-MODERN-AUTHOR-122)** |
| A04 / B06 | T01 / K01 | first | ticked | removed | removed | removed |
| A07 / B07 | T01 / K01 | all | ticked | removed | removed | removed |

- The result says "0 slides kept, 4 removed. All slides were removed; the layouts, master and theme remain." Nothing says the box was skipped.
- Same bytes on Chromium, Firefox, WebKit and iPhone 13 / Pixel 7 emulation (analysis/engines-identical.txt).

## Why
pptxTemplate (now/js/pptxTemplate-JrwGyR4r.pretty.js, line 190): `e.removeNotesAndAuthor && n !== "none" && (o = (await H(o, {...})).bytes)`. The clean step is skipped whenever keepSlides is "none".

## Why it matters
"Layouts only" is the mode people pick to hand a template to a team or a client. They tick the box because they want their name off it. The file leaves with their name, their company and the names and user IDs of everyone who commented, and the page says nothing.

## Fix
- Run the clean step for "none" too (authorInfo, comments, comment authors, modern authors). Notes do not matter there, but the docProps do.
- Change the label to "Remove speaker notes, comments and author names" (not "from the kept slides"), since authors live in the file, not on slides.
- Show a line in the result: "Author, company and comment authors removed."
- Retest: test-cases T1.

Severity: P1. The user explicitly asks for removal and the output silently keeps personal data. It is not hidden slide content newly exposed, so it is not ranked P0 here; see Q1.
