Sent: 2026-11-30 15:19 ET

# F5 (P3): wording, defaults and smaller output details

Generated 2026-11-30 15:18 ET.

| item | detail |
|---|---|
| Plural grammar | "1 chart were resized as frames", "1 SmartArt diagram were…", "1 shape now sit partly or wholly outside" |
| How-to vs the page | "Old .ppt files: open them in PowerPoint and save as .pptx first", but .ppt is accepted and converted on the server (E04 works) |
| Fit hint | "everything stays on the slide" is untrue for parked content (F1) and for full-slide pictures' proportions (F2) |
| Default target | a 16:9 deck preselects 4:3, and every other size preselects 16:9. The deck is built at once, but that is reasonable; no download happens before a click |
| Same size | 16:9 → 16:9: "The presentation already has this size." (good) |
| Round trip | 16:9 → 4:3 Fit → 16:9 Fit keeps text at 75% and the content pillarboxed. A round trip is not lossless; say so in the FAQ |
| Text scaling | scales rPr/defRPr sz, spcPts, marL/marR/indent and line widths in slides, layouts, masters and charts (PASS). Not scaled: presentation.xml `defaultTextStyle` (sz 1800 stays) and character spacing (`spc`/`kern`). Text that inherits from the presentation defaults keeps 18 pt |
| Minimum text | 1 × 1 in: text clamps at 1 pt (sizes 100/180/330), shown as "text at 8%"; it would be good to warn "text below 6 pt" |
| Size limits | 1–56 in enforced with clear messages (C03–C06); "abc" → "Type a width and a height." (PASS) |
| Presets | no portrait presets (A4 portrait, Letter portrait), no social sizes (1080×1080, 1080×1920, 1920×1080 px) and no 16:9 at 10 in. Custom in px works (A09, A10) |
| PowerPoint terms | Fit = PowerPoint's "Ensure Fit", Fill = "Maximize". Naming them would help people coming from PowerPoint |
| Zip | output deflated (PASS) but adds 5–6 folder entries (`ppt/`, `docProps/`…), the same as other tools |
| app.xml | rewrites "Slide Titles" from the slides, including hidden slides' titles (SECRET-HIDDEN-SLIDE-128 now in docProps/app.xml). PowerPoint does the same on save, so this is not new exposure beyond PowerPoint |
| Metadata | author, last modified by, company, keywords, comments and custom properties are all kept (Q2) |
| Cap dialog | mentions the "Created with FreeDailyPro.com" mark on "PDFs and images", which is irrelevant for .pptx |
