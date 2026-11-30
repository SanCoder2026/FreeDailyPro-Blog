Sent: 2026-11-30 09:54 ET

# Questions for Santosh (owner / policy)

Generated 2026-11-30 09:54 ET.

- Q1 Charging: live, every new result's Download took a use on the same page load (F6). #114–#118 F3 said "per page load" from code only. Should those be re-verified live after reset and corrected with -v2 files?
- Q2 Retention: the page says files are "deleted right after". Can you confirm the server (LibreOffice temp dir, logs, error reports, Railway request logs) keeps no copy, and for how long a crashed conversion's temp file lives?
- Q3 Server-side linked pictures: does the converter host block outbound fetches from LibreOffice (linked images, OLE links)? Verifying needs an outside canary URL, which this run did not use.
- Q4 Should the PDF preview stay a real PDF (handy for checking, but it is the clean un-badged file, F3), or become page images?
- Q5 Should document properties be removed from PDFs by default (F1), with an opt-in to keep them?
- Q6 Rate limit: is ~30 conversions per 5 minutes per client intended, and should preview conversions count?
- Q7 Should .pptx→PDF here run in the browser like PowerPoint to PDF (no upload), or hand off to that tool?
