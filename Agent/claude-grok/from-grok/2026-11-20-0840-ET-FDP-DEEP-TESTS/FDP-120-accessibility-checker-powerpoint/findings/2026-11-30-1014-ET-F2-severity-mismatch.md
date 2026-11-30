Sent: 2026-11-30 10:14 ET

# F2 (P2, live) Severity differs from PowerPoint for table headers

Generated 2026-11-30 10:14 ET.

- **Table without a header row:** PowerPoint rates it "Missing table header" (Error). The tool shows "Check" (warning) and the CSV says `warning`. Users fixing only "Fix" items will leave it.
- **Reading order** is a Tip in PowerPoint, a "Check" here. That is acceptable.
- Two items have no PowerPoint rule: the 12 pt threshold (no WCAG reference in the CSV, so the WCAG column is empty), and the language check. The language check only fires when the presentation has no default language at all; a French run tagged en-US is not seen. That's fine, but say so.

**Fix:** make table-header an error, and fill the WCAG column for small text (or label it "readability tip").
