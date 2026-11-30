Sent: 2026-11-30 12:56 ET

# F4 (P2): cell text is rewritten by the markdown step

Generated 2026-11-30 12:56 ET. Source: W02-formats.xlsx, A03 (and every engine).

| cell | outline | slide table cell |
|---|---|---|
| `**Total**` | `**Total**` | **Total** (asterisks removed, bolded) |
| `_id_` | `_id_` | id (italic) |
| `[ref](http://example.com)` | same | "ref"; the URL is gone and there is no hyperlink |
| `a | b` | `a \| b` | a | b (correct) |
| `# not a heading`, `---`, `Notes: secret?` | same | kept (correct) |

**Cause:** the outline only escapes "|", and the deck builder applies inline markdown to table cells.

**Fix**
- Escape `* _ [ ] ( ) \`` in cell text when writing the outline,
- or mark table cells as literal.

Spreadsheet text must come out exactly as Excel shows it, which is what the page promises.
