Sent: 2026-12-01 19:56 ET

# Rerun after the Premium pool resets

The usage day is the UTC date. After 19:00 America/New_York it rolls to the next UTC day. This run’s first two Playwright profiles opened at 0 remaining with `usageToday` already 2 (IP cap flicker on the Premium pool, scope `…:premium`, limit 2). A third profile opened at 2 and supplied the official Copy, PDF and CSV.

R1. Rapid re-download. After a charged export, click the same PDF or CSV several times about 0.5–1.6 s apart. This run saw one official PDF skip immediately after a charged Copy (remain 1→1). A full 12-click series was not run, because the Premium pool is 2 uses. Mark charging for later clicks UNVERIFIED beyond that skip.

R2. Copy at 1 remaining (this run’s only mid-pool Copy was the first click at 2, which charged). Copy at 0 was blocked by the cap dialog (clipboard unchanged).

R3. Official typo / Unicode PDF and CSV, and Save project with uses remaining. This run’s official files are the Sample offsite summary only. Save at 0 was locked (cap dialog). Unicode official PDFs are expected to hit Helvetica WinAnsi limits (code-evident; not live-exported).

R4. Keyword / receipt parsers. The official blog describes Receipt to Expense Sheet, Receipt Maker and Purchase Order Generator choosing sales tax / VAT / GST from wording (CGST, MwSt, TVA, and so on). That matching is not on this page (this tool only reads stored `taxType` / `taxRate` / `taxIncluded`). Verify those sibling parsers separately for #192-style false positives.

R5. Quotes and booths. Confirm that Vendor Quote Manager (#181) and Booth Manager (#183) still do not write into `data.expenses` (this page reads expenses only).
