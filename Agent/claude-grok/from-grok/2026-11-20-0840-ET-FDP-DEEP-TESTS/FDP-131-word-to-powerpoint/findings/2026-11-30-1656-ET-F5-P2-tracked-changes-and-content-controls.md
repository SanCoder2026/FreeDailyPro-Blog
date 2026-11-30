Sent: 2026-11-30 16:56 ET

# F5 (P2): tracked changes: moved text is lost; pending insertions go in without a note

Generated 2026-11-30 16:56 ET. Case A01 (D01 has one insertion, one deletion and one move, all unaccepted).

| in the .docx (tracked, not accepted) | on the slides |
|---|---|
| insertion `INSERTED-PENDING-131` | **shown** (as if accepted) |
| deletion `SECRET-DELETED-131 removed wording` | not shown (correct; deleted text does not leak) |
| move: from `MOVED-OLD-POS-131` to `MOVED-NEW-POS-131` | **neither shown: the moved text is lost** |
| content-control placeholder "PLACEHOLDER-131 Click or tap here to enter text." | shown as text |

- No note says the document had tracked changes, or which version (with or without them) the slides show.
- Comments (`SECRET-COMMENT-131`, `SECRET-COMMENTER-131`), footnotes, endnotes, the text box, headers and footers are **not** on the slides (correct, and listed in the notes, except endnotes).

## Why
The run walker descends into `ins` but not `moveTo`; `del`/`moveFrom` are skipped. Placeholders (`w:showingPlcHdr`) are not recognised.

## Fix
- Treat `moveTo` like `ins` (and keep skipping `moveFrom`/`del`).
- Add a note: "The document has tracked changes; the slides show them as accepted." Optionally offer "original".
- Skip content controls showing placeholder text.
- Retest: test-cases T5.
