Sent: 2026-11-30 14:47 ET

# F3 (P3): information on the page that does not match the files

Generated 2026-11-30 14:47 ET.

| claim on the page | what the file has |
|---|---|
| Startup pitch card: "The ten slides investors expect, in the usual order." | The same card says "9 slides". The deck has 9 slides, including the cover and the "Thank you" slide, so 7 content slides. |
| About: "Each has … speaker notes that say what goes where"; meta: "with example text and speaker notes" | Only **12 of 65** slides have notes (pitch 5, QBR 1, kickoff 1, proposal 2, lesson 2, talk 1). **Product launch and Team status update have none.** |
| Button: "Open in Slide Deck Maker" | The page it opens is titled "Presentation Maker" (Premium, F1/Q2) |
| FAQ: ".potx files were checked in LibreOffice and have not been tried in desktop PowerPoint" | This is honest. The .potx content type is correct (`presentationml.template.main+xml`) and LibreOffice renders it. A desktop PowerPoint check is a rerun row. |
| docProps/app.xml: Application "Microsoft Office PowerPoint" | The file was made in the browser. This is common practice, but it is not accurate. |
| Cap dialog at Download: the pass removes the "Created with FreeDailyPro.com" mark from "PDFs and images" | Irrelevant for .pptx/.potx. These decks have no mark at all (same as #124–#126). |

**Fix**
- Change the pitch line to "The nine slides…" (or add the missing slide, such as Competition or Use of funds).
- Add one note to every slide, or reword the claim.
- Rename the button.
- Use deck wording in the cap dialog.
