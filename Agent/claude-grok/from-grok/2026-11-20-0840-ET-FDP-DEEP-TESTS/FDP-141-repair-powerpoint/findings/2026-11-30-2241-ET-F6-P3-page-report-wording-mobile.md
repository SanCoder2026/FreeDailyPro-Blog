Sent: 2026-11-30 22:41 ET

# F6 · P3 · Report wording, output details, page, SEO, mobile

Generated 2026-11-30 22:41 ET. Evidence: dom texts, evidence/results/side/side.json, evidence/matrix, evidence/blog/sitemap.xml.

- **Report wording:** identical lines repeat (H1: 8× "A slide id was duplicated…"; C06: 3× "A link to ppt/slides/slide4.xml (a slide) was removed…"; C01: 5× "A slide entry … pointed at nothing"). C11b lists "slide 99 had lost its link to a layout and was attached to the first layout" under **Fixed** and "ppt/slides/slide99.xml was in the file but nothing pointed at it, so it was left out" under **Could not be kept**. An orphan the user deliberately removed is reported as "Could not be kept", which reads as a loss.
- **Output:** 21 empty folder entries added to the zip (`ppt/`, `ppt/slides/`, …), harmless but non-standard; `[Content_Types].xml` rewritten even when nothing was wrong with it.
- **Mobile:** 360 px 377/360 (header icon button, cross-tool); the preview strip scrolls inside its box (fine).
- **Locales:** /ar → 404; es, de, fr, hi, pt, ja, zh → 200 in English.
- **Blog/video:** no blog post (the sitemap has blog/repair-pdf); no video.
- **Matrix (22:35–22:40 ET, evidence/matrix):** 10 devices 200; iPhone SE 329/320 (cross-tool), others fit; ja desktop 1369/1366; axe desktop: label-content-name-mismatch (serious) + region; Pixel 7: color-contrast (serious); $1 / $4.99 in all 6 geo contexts.
