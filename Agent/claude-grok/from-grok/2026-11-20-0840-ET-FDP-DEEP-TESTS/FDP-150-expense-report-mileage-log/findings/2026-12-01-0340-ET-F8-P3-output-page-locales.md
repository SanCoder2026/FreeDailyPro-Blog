Sent: 2026-12-01 03:41 ET

# F8 · P3 · Output details, page, a11y, mobile, locales

**Output:**
- **Non-Latin text is printed as images.** CJK, Arabic and emoji show correctly, but pdftotext gets nothing (fonts: Helvetica/WinAnsi only; `pdfimages` lists 8 images on page 1 of SPEC). It can't be searched or copied, and screen readers can't read it. The page warns about emoji only.
- **Old dates:** trips before 2025-01-01, or undated, use the first table row (2025: 70¢). IRS 2024 business was 67¢.
- **File names** are always `expense-report.pdf`, `expenses.csv` and `mileage-log.csv`: no name, period or non-Latin text, so every report has the same name.
- **Paper:** Letter only; no A4.

**Page:**
- **mobile overflow:** 320 px → 334 (header icon button and a min-h-11 button) (cross-tool);
- **/ar 404** (cross-tool);
- es, pt, fr, de, ja, hi, zh, ko and id serve the English title and body; ja desktop overflows;
- **axe:** label-content-name-mismatch (serious, 1) and region (desktop); ad-label colour contrast (Pixel 7). The ad item is a placement/style fix only;
- per-row labels repeat ("Category", "Amount", "Miles", "From" … on every row). Unique labels like "Expense 2 amount" would help screen readers;
- no Guides/blog section, no blog post for this tool (sitemap checked), and only the YouTube channel link;
- schema: SoftwareApplication, FAQPage, BreadcrumbList; title, meta and canonical are fine.
