Sent: 2026-11-30 18:28 ET

# F2 (P1, live, *sim*; Q1 asks whether this is P0): "Clean for sharing" and the "Email-ready" recipe leave private data in, and the report only lists what it did look at

Generated 2026-11-30 18:28 ET. Same pptxClean module as Clean PowerPoint (#122); byte-identical apart from the source-map line.

## Results (canaries are fake; analysis/ana-main*.json "survived")
| case | settings | what is still in the "finished" deck |
|---|---|---|
| B01 | K02, Clean with every option + Strong | 25 of 29 kinds: hidden shape, off-slide text, text behind a picture, alt text, tooltip, hyperlink base, **file:///C:/Users/SECRET-USERNAME-122/Payroll.xlsx** link, intranet URL, OLE author/filename/data, chart workbook, customXml, tags, sections, custom show, orphan part, printer settings, template, version, status, identifier, layout names/text |
| B02 | K02, **Email-ready** recipe | the same 25 of 29 |
| B05 | K01, every Clean option | 36 of 48 kinds, incl. category, description, subject, keywords, custom properties, label, **photo GPS, camera and artist** (exiftool) |
| B06 | S07 (realistic sales deck), every option | 31 of 37 marked items ([L01]…[L49]), the client's name, a link with **ssn=123-45-6789**, a mailto |
| C02 | P01, all steps (9 of 19 kinds) | hidden shape, hidden group, white-on-white text, off-slide text (also moved on, F1), title/subject/keywords/comments properties |
| F01 | X01, all steps | **javascript:, vbscript: and data:text/html links** and tracking links (kept as they were; the tool adds none) |
| I11/I12 | .ppt / .odp (server-converted), every option | same as C02 + GPS |

- On K02 the report says "No speaker notes found · No comments found · No hidden slides found · **No author, company or revision details found** · No stored preview picture found", and the page sells the result as "a finished .pptx **ready to send**" (meta description) with "Email-ready" as a recipe. A user cannot tell that the deck still carries a Windows user name, an intranet URL and a payroll path.
- The #122 F1 wording ("The file can be shared as it is") does **not** appear in the Finisher: its report lists steps, not a verdict. That is why this is filed P1 (like #122 F2), with Q1 asking whether it should be P0 given the "ready to send" claim.
- What does work: notes, comments (classic and modern), hidden slides (when ticked), author / last modified by / company / manager / revision list, thumbnail. GPS is removed only when a picture is re-saved by compression (B01/B02/E03), not by cleaning.

## Fix
- Run the same scan Clean PowerPoint needs (#122 fixes) and, in the report, list what is **still** in the deck: hidden/off-slide/covered text, links (file:, intranet, javascript:/vbscript:/data:), embedded files, properties, photo location.
- Make "Email-ready" include "Hidden slides" and "remove photo location" (lossless EXIF strip), or rename it so it does not suggest the deck is safe to email.
- Change the meta description from "ready to send" to say what is done, until the scan is complete.
