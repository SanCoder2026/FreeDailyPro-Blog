Sent: 2026-11-30 20:58 ET

# F3 · P2 (privacy) · The first deck's properties and comments win silently; hidden slides unhidden in picture mode

Generated 2026-11-30 20:57 ET. **No P0:** nothing private from one deck becomes visible or newly exposed in a way the user can't see. Q1 asks whether the owner sees it differently.

## Properties (title, subject, author, last editor, keywords, company, custom)
| case | first deck | merged file properties |
|---|---|---|
| m-ab | D1 | ALPHA-DOCTITLE / ALPHA-AUTHOR / ALPHA-EDITOR / ALPHA-COMPANY / ALPHA-CUSTOMPROP |
| m-ba-reorder (D2 moved up) | D2 | **all BETA-*** |
| m-abc | D2 | BETA-* |
| m-a5-private | D1 | ALPHA-*; D5's "Payroll summary" never appears in properties |
| pictures (m-ad-pic, m-ab-pic-hidden) | – | title "Merged presentation", no author/company, new dates |

- Never mixed: always 100% the first deck's. The later decks' properties are dropped.
- **Nothing on the page says so.** The user who puts a client's deck first sends a file whose File → Info shows the client's author/company. The one who reorders changes whose name is on the file without knowing.
- core `modified` keeps the first deck's old date (P3).

## Comments
- The first deck's comments and **comment author** (ALPHA-COMMENTER) stay. The later decks' comments are dropped.
- The page says so ("1 comment in the later files was left out. The first file keeps its own.") ✓. It does not say the first deck's comments go out with the merged file. Suggest a "Remove all comments" tick.

## Hidden content
- Editable mode: hidden slides stay hidden (`show="0"`), and the cards say "(1 hidden)" ✓. Hidden shapes are copied unchanged (still hidden) ✓.
- Picture mode: hidden slides are left out by default ✓. With "Include hidden slides (N)" ticked they become **ordinary visible slides**: no hidden flag, no mark. The user asked for them, so this is P2/P3. Better: keep them hidden in the output.
- Hidden shapes are **not** drawn into the pictures (OCR of all 10 slide images: ALPHA/BETA-HIDDEN-SHAPE absent) ✓.

## Charts with cached/embedded data (D5 "Payroll summary")
- The embedded workbook is carried **byte-for-byte as in its source deck**. It holds an unplotted column (HIDDEN-COL-SECRET-135), a hidden sheet "Salaries" (SALARY-SHEET-SECRET-135, 250000), a veryHidden sheet and an external link path (\\fileserver\finance\Payroll-SECRET-135.xlsx). All are fake canaries. It is not newly exposed and is the expected merge behaviour.
- Q2: should the tool mention that charts carry their full workbooks (with a pointer to Clean PowerPoint)?

## Fix
- After merge: "File properties (title, author, company) come from the first deck: <title>, <author>. [Use the first deck's] [Clear them] [Edit…]".
- A "Remove comments" tick.
- Keep included hidden slides hidden in picture mode.
- Update the modified date.
