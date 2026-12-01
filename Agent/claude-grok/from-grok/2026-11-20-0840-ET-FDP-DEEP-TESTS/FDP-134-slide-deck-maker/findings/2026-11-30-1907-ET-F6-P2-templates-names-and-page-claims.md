Sent: 2026-11-30 19:08 ET

# F6 (P2): starter templates ship example text as real content; page, guide and template links contradict the app

Generated 2026-11-30 19:07 ET.

a) **Starter templates fill real values, not placeholders.** "Open in Slide Deck Maker" from PowerPoint Templates (#127) opens `?template=<id>` (8 starters). Each fills the fields with example text: title "Company name", presenter "Your name, date", "$0B Total market", "$0 Raising / 0 months", "name@company.com". These are ordinary text, not grey prompts. The preview gives **no** warning that template text is still there (T-* cases: warnings empty), and the downloaded deck carries it, including docProps **author "Your name, date"** (ana-main.json). Someone in a hurry sends "$0B Total market" to an investor. Wanted: real placeholder prompts (hasCustomPrompt text that vanishes), or a warning "3 slides still have template text".

b) **The page contradicts itself:**
- "Step 2: add slides of **seven** kinds" and "Limitations: **Seven** slide kinds" vs the About text, the guide and the app: **eight** (chart from CSV).
- "When not to use it: **If you need charts**, SmartArt, animations or your company template, build in PowerPoint", but the app makes native, editable charts.
- "The result has not been checked in desktop PowerPoint." on a Premium page (Q6).

c) **Three names:** the page and h1 say "Presentation Maker"; PowerPoint Templates' buttons say "Open in **Slide Deck Maker**"; the Presentation Finisher page links "Slide Deck Maker"; both guides say "Slide Deck Maker" and "Presentation **Studio**" (the Finisher's old name). The slug is slide-deck-maker (Q5).

d) **The guide's advice is out of date.** "Build a Clean Slide Deck From an Outline" tells the reader to "export charts from her spreadsheet as PNG, import them", but the app now makes native charts from CSV, and it lists the eight kinds correctly. It ends with "If you want a slide-kinds cheat sheet next, contact …".

e) **Metadata (P3):** the "Presenter and date" text becomes docProps creator and lastModifiedBy. docProps/app.xml says Application "Microsoft Office PowerPoint", which is pptxgenjs's default, so the file claims it was made in PowerPoint. The Privacy text could say the presenter line is saved as the file's author.

Fix: placeholder prompts or a template-text warning; correct "seven" → "eight" and drop "If you need charts"; one name everywhere; refresh the guide; set Application to "FreeDailyPro Presentation Maker".
