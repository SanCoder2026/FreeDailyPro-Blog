Sent: 2026-11-30 14:47 ET

# F4 (PASS): privacy, metadata and output files

Generated 2026-11-30 14:47 ET.

**Privacy: PASS**
- **No uploads.** The page has no file input, so no logo or other file is ever sent.
- The decks are built in the page from fixed text.
  - Requests during preview and download were only site analytics (funnel.hit and insight.hit; the largest POST body was 445 bytes during preview and 246 bytes during save) and usage.check.
  - The only non-site hosts were the site-wide reCAPTCHA frame and the Product Hunt badge.
- **No author leaks.**
  - dc:creator and cp:lastModifiedBy hold the template's own placeholder text ("Your name, date", "Team name, date" and so on), not a real name, account or device.
  - dc:title is the deck title. Company, keywords and description are empty.
  - There are no custom properties, comments, revision data or thumbnails with user data.
  - A small suggestion (P3): set lastModifiedBy empty, so a user's later "Last modified by" doesn't start from placeholder text.
- **No watermark, no external targets and no hyperlinks** in any file.

**Fonts and pictures: PASS**
- Fonts are Calibri, Arial and Georgia only. Nothing is embedded, so there is no font licence question.
- No template contains a picture, icon or media file, so there is no stock-image licence or attribution question today. Q3 covers what happens if pictures are added.

**Files: PASS (*sim*)**
- All 16 blobs (8 .pptx, 8 .potx) are 36–44 KB.
- Entries are deflated, except 15 zero-byte folder entries that are stored (harmless; P3: drop them).
- All 8 .pptx open in python-pptx. The 8 .potx open after their content type is swapped; python-pptx refuses templates by design.
- LibreOffice renders all 8 .pptx and 1 .potx cleanly (evidence/analysis/render), with metric-compatible fonts substituted.
- The content is identical across Chromium, Firefox, WebKit, iPhone 13 and Pixel 7 (engines-identical.txt; only timestamps differ).

**Shared builder bugs (control characters, links, RTL): N/A here**
- The text is fixed, and the page takes no input, so none of these can be reached from this page.
- They can be reached through Presentation Maker, which builds from user text. That page is covered in its own test.
