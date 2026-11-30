Sent: 2026-11-30 18:28 ET

# F10 (P2/P3): workflow, "wow", phones, accessibility, content and SEO

Generated 2026-11-30 18:28 ET. Ads: placement notes only.

## Workflow and wow
- **Good:** one drop → six clear, numbered steps with one-line explanations → "Prepare the deck" in 3–10 s → a step-by-step report, a before/after table and a Before/After slide viewer with thumbnails. Recipes (Email-ready, Print, Accessibility-first) plus save/load are a real Premium touch. This is the most "finished" PowerPoint page tested so far.
- **What takes the wow away:** the report contradicts itself (F5: "worse" accessibility caused by its own watermark, wrong slide counts, "Slide 1: Slide 1:"); the default run (accessibility only) gives back the same file and still asks for a trial use (F5 i); off-slide text appears on the After preview without a warning (F1).
- **Missing for a Premium finisher** (compared with doing it by hand in PowerPoint or with Canva/Google Slides "download as"): export to PDF in the same pass (the guide sends users to PowerPoint to PDF afterwards), a "target size for email" (e.g. under 10 MB), fixing alt text (the step only reports), fonts (the linked guide is titled "Fonts, Size and Notes" but there is no fonts step – Replace Fonts exists as its own tool), redaction, several decks at once.
- The recipe name uses the browser's **window.prompt** (blocked in some in-app browsers; not styled; not translated) (P3).
- "Want AI to do the finding? Try AI Presentation Maker" – "the finding" reads like text from another tool (P3).

## Phones and devices
- iPhone 13 / SE (emulation): no sideways scroll; small targets: "Get a Day Pass to download" link 158×16 (twice), "Premium application: what does…" 86×24, Previous/Next slide 38×32 (P3).
- Matrix (10 devices, real WebKit for iPhone/iPad): all 200; ja desktop 1369/1366 (3 px sideways scroll); locale pages: title and tool text stay English on es/pt/fr/de/ja/hi/zh/ko/id (h1 "Presentation Finisher"); **/ar/tool/presentation-studio is 404** (P2, like every PowerPoint tool so far). Geo contexts: prices $3/$9.99 everywhere.
- WebKit (Safari): the After thumbnails lose pictures (slide 2 of P01 shows only the black box) (P2; #120 F6).

## Accessibility (axe)
- Empty page: 0 violations in main. Loaded: aria-allowed-role (slide thumbnails are buttons with role=listitem), heading-order (Before/After are h3 after an h1) – minor/moderate. Matrix: label-content-name-mismatch (serious, 1), colour contrast 2 on an ad container label on Pixel 7 (placement/label styling only).
- 29 Tab presses from the top to the drop zone (header, strip and Quick Buy first) (P3).
- The report status is announced (role=status) – good.

## Content and SEO
- Title "Presentation Finisher - Prepare a Deck in One Pass | FreeDailyPro", good meta (but "ready to send", F2), canonical, hreflang 10 + x-default; default og:image.
- **Three names:** URL presentation-studio, page "Presentation Finisher", report "Presentation Studio report", guide "Use Presentation Studio…" (Q5).
- No blog post for the slug (/blog/presentation-studio and /blog/presentation-finisher: not found); one guide (Finish a Deck for Sending: Fonts, Size and Notes) describes it well apart from the name and "fonts"; no video on the page.
- No links to the six single tools it is built from, and none of them links back in its rendered page (Resize Slides, Add Slide Numbers, Watermark, Accessibility Checker, Clean, Compress checked; collapsed info sections not opened there). Related tools: Presentation Converter, PowerPoint to PDF, PowerPoint to Images, Extract from PowerPoint.
- "Results have been checked in LibreOffice, not in desktop PowerPoint" appears twice on a paid page (Q6).
- Ads: on phones the after-tool ad sits between the report and the info sections; keep it in a reserved slot below the Before/After viewer so the report and the download buttons stay together (placement only).
