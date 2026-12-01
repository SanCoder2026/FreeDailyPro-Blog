Sent: 2026-12-01 15:43 ET

# F2 — Completeness, record vs head counts, access on the PDF, import (P2)

**What the tool is good at:** assigning guests to numbered tables, packing plus-ones as seats, keep-together / keep-apart, over-capacity warnings, unmet-rule sentences, writing `guests[].table` back into the Event project, and exporting a seating plan, a CSV, an A–Z find-your-table list and QR table cards.

**Gaps vs a full seating product (honest if the FAQ names the right sibling):** no drag-and-drop floor plan, no table shapes, no first-class head table or VIP beyond the optional sizes box, no isolated print-per-table sheet, no "do not seat together" UI beyond the keep-apart box, Table is a `<select>` (no touch-drag on this URL). Event Seating & Floor Planner (Premium, #180) is the layout app; the Suite ribbon already says "used in Event Seating & Floor Planner."

**Record vs heads.** On the labelled rich set, auto-seat uses 15 heads of 80 seats (65 free) across 12 eligible records. The Seated tile and the official PDF subtitle say **"12 guests seated at 2 tables."** Table headings, Free seats and CSV `Seats` correctly use heads (Table 1 8 of 8, Table 2 7 of 8; Maya 2, Sofia 3). A caterer who reads only the subtitle under-counts by three seats. Fix: say "12 parties, 15 seats, at 2 tables" or count heads in the tile and subtitle.

**Access notes missing from the seating PDF.** Dietary tags are printed ("vegetarian", "no nuts"). Jordan Lee (wheelchair) and مريم حسن (step-free access) have no access note on `seating-plan.pdf`. The official CSV has the Access column filled. The printed plan handed to staff should carry access the same way it already carries diet.

**Import.** `import-rich.csv` (UTF-8 BOM, formula name, CJK, Arabic, declined) imported 7 guests in the browser, uncharged. `import-semicolon-nom.csv` (`Nom;Organisation;Statut;Table`) was rejected: "The file is missing the required column: Name." Import **merges** into the open list (`[...current, ...incoming]` in guestImport); it does not replace it. There is no Excel or Word export (the #158 `nodebuffer` Word failure is N/A here).

**Sample vs policy.** The sample arrives with 5 confirmed guests pre-seated and 2 still loose. The policy sentence on the same screen says invited and waitlist guests get a seat. Auto-seat on the rich fixture does seat invited and waitlist guests. Treat the sample as incomplete demo data, not a second seating rule.
