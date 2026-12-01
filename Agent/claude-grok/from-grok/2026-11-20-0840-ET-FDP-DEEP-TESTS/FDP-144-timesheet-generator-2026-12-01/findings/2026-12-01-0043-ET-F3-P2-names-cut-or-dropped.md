Sent: 2026-12-01 00:44 ET

# F3 · P2 · Names cut or dropped without notice — 2026-12-01 00:43 ET

- **Over 100 names:** S10 typed 130 lines → "100 sheets", PDF 100 pages (Person 1–100). Persons 101–130 are dropped with no message (`ve(e, a = 100)`).
- **Long names:** each name is cut to 80 characters, and the PDF prints only the first wrapped line of the name field. S1's 106-character name printed as "Bartholomew-Alexander Montgomery-Fitzwilliam" (44 characters). No warning on the page.
- **`;` splits a person:** S11 had 5 lines but made 6 sheets (`;semi;colon` → "semi", "colon"). The label says "Names (one per line…)". A name like "Lee; contractor" becomes two people.
- **Non-Latin text as pictures:** Arabic, Chinese, Japanese and emoji names and ja/ar dates and currency signs are drawn as images (pdfimages: 3 images in S1, 28 in P2). They look right (evidence/analysis/S1-headers.jpg, P2-top.jpg) but can't be searched, copied or read by a screen reader. The page says "Labels are in English".
- Pass: formula-like names (`=HYPERLINK(...)`, `+1+1`, `-2+3`, `@SUM(A1)`) print as literal text, and HTML-like text prints literally. There is no CSV/Excel output, so formula injection is N/A.

**Fix:** show "30 names over the 100 limit were left out" and "N names were shortened"; shrink the font to fit long names; split only on new lines (or say so in the label).
