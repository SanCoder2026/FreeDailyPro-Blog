Sent: 2026-12-01 11:05 ET

# Instructions (FDP-160)

- Read REPORT.md (22 checks near the end), then PRIORITIES.md, findings/ and RERUN-AFTER-RESET.md.
- Modes:
  - **real** = the unpatched page as a guest (pool state per row in REPORT);
  - **sim-module** = the site's own `docBuilders` (proposal) and `legalDocUtils` (PDF, Word) imported from /assets into a live page and called directly; the PDF is built with the builder's own no-download option and the Word Blob is recorded as it is made; no gate, no use;
  - **dom** = on-page values, including the Preview, which uses the same builder; **seeded** = not used.
- No sign-in, no card, nothing paid, no ads clicked. Quick Buy stopped at the email prompt.
