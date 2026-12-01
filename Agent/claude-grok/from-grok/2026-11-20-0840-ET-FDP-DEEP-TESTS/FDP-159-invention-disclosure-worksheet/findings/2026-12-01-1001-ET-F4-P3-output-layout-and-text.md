Sent: 2026-12-01 10:02 ET

# F4 · P3 · Printed sheet: layout and text · 2026-12-01 10:01 ET

- **Long text:** an unbroken 380-character link in the description is cut at the page margin in print (only 102 characters reach the page); on screen at 360 px the same text widens the page to 2,764 px. Fix: `overflow-wrap:anywhere` on the preview fields.
- **Dark background graphics:** the site is dark-themed; with "Background graphics" ticked in the print dialog the card prints as a navy box with dark text (`live/print/print-light-bg.pdf`). Fix: `background: white !important; color: black` on the print area in print CSS.
- **No page numbers, no "Confidential", no per-page initials** in the sheet itself (F2).
- **Dates:** printed as typed ISO (2026-03-14) — unambiguous (no MM/DD vs DD/MM misread). No range check: 2099-12-31 (future conception), 0001-01-01 and a 5-digit year (22026-03-11 after typing 31122026 in Chromium's date box) print without a warning.
- **Non-Latin text:** printed as real, selectable text with the system fonts (Japanese, Arabic, emoji); Hindi showed as boxes on the test machine for lack of a Devanagari system font (the site embeds no font for it). File name: the browser uses the page title "Invention Disclosure Worksheet - Online Template | FreeDailyPro" for every sheet, so saved files are not named after the invention, and the PDF title metadata is that page title.
- **Signature block:** one inventor line for several inventors (F2).
