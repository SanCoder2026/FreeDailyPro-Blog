Sent: 2026-11-30 18:28 ET

# F5 (P2, live, *sim*): the report and recipes say things that are not true

Generated 2026-11-30 18:28 ET.

| # | what | evidence |
|---|---|---|
| a | **Slide count after cleaning is wrong:** "Removed 1 hidden slide" and then "Slides: 4 → 4" (the file has 3); K01 "5 → 5" (file has 4) | C02, B05 report vs python-pptx |
| b | "(improved)" for 30.0 KB → 29.9 KB, "(worse)" for 292 → 292 KB: the table rounds first, then labels | S00, A01 |
| c | "Slide 1: Slide 1: the title…" – every finding repeats the slide label | all reports |
| d | "1 shape now reach outside the slide" (grammar), and the meaning is wrong (F1) | C02, G03 |
| e | The downloaded report is titled **"Presentation Studio report"**; the page is **"Presentation Finisher"**; the linked guide says "Presentation Studio"; the URL is /tool/presentation-studio | report .txt, blog |
| f | A recipe with an unknown size id ("zzz") is applied silently as **Widescreen 16:9**, the 4:3 deck is widened and "0 shapes scaled"; the status says "Recipe applied: Slide size" | G02 |
| g | A deck with a custom show that lists a hidden slide fails as a whole when Hidden slides is ticked: "The cleaned file would not be consistent, so it was not produced (ppt/presentation.xml refers to rId10, which has no relationship)." – no deck, no other step | B07 (K03) |
| h | Duplicate slide numbers when the deck already has typed numbers: slide 4 gets "4" twice; "Page 5 of 8" gets a second "5" (#121 F1) | F03 (N04) |
| i | Default run (accessibility only) gives back the **byte-identical** file and still offers "Download the finished deck" (gated, uses a trial use) | C01, F04 (749,663 B = input) |
| j | Bad recipe files get the right messages (not JSON / not a Finisher recipe / newer version); long names are cut to 60 | G04–G06, G03 |

## Fix
Count slides from the output; compare unrounded sizes and say "about the same" under 1%; drop the duplicate label; one product name everywhere (Q5); refuse unknown size ids ("This recipe's slide size is not available"); remove the custom-show entry when its slide is removed (shared pptxClean fix); skip slides that already have a number (or offer "replace existing numbers"); when nothing in the deck changed, say so and offer only the report.
