Sent: 2026-12-01 08:52 ET

# F5 · P2 · Pitch outline breaks prices and repeats a slide · 2026-12-01 08:51 ET

- The outline splits sentences on ".", "!" and "?" with no check for digits: "Office box at $49.99 a week" becomes **"Office box at $49. 99 a week"** (in the PDF the two parts are separate bullets "$49." and "99 a week…"). Any price, version number or "e.g." is cut.
- **Solution** and **Product and pricing** take the same section (Products, services and pricing), so the two slides are identical; the second sentence of Problem and solution (the actual solution) is only used when Products is empty.
- "extra loaves at $4." keeps a trailing dot as a full sentence.

**Fix (suggested):** split only on a stop followed by a space and a capital letter (not between digits); take Solution from the second half of "Problem and solution".
