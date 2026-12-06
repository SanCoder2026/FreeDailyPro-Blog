Sent: 2026-12-06 02:48 ET

Sent: 2026-12-06 02:47 ET (America/New_York)

# PRIORITIES — FDP-205 Print & Publication Studio

## P0

None found on the guest path. No project or PDF data was posted to FreeDailyPro servers. The paywall price matches JSON-LD ($29.99). Checkout was not started (sign-in required first).

## P1

1. **Paywall feature list promises a cover file that the ZIP does not build.** Live card: “Issue packet ZIP: both PDFs, cover and contents sheet, and a manifest with checksums.” `oe()` / `Me()` pack only print PDF, web PDF, contents sheet, and the manifest. The “What you get before you pay” list already omits a cover. Align the feature bullet (and any Brand Studio “cover” wording) with the builder, or actually add a cover file.
2. **The page-size control does not drive the print or web PDF.** `Ge()` / `Je()` use each part’s own page box plus trim. `pageSize` is only used for the contents sheet paper and the “Print size: {label} plus N mm…” sentence. A user who picks US Letter and attaches A5 parts still gets an A5+trim print file labeled as Letter on the contents sheet.
3. **A5 contents sheets are drawn on A4.** `Qe()` sets `paper: a.pageSize === "a4" || a.pageSize === "a5" ? "a4" : "letter"` because `simplePdf` only supports those two. Code-replay: A5-claimed contents is 595.28 × 841.89 pt (A4) while the line still says “Print size: A5…”.
4. **Locale shells are English, and `/ar` 404s.** `/es`, `/fr`, `/de` set `html lang` but title, H1, paywall, CTA (“Start 7-day trial · $29.99/mo”), and FAQ stay in English. Raw HTML hreflang is only en / es / x-default; the client later injects more locale URLs that are not translated. `/ar/tool/print-publication-studio` is 404.
5. **Related-tool chips on this page point at book interiors, not the tools the Studio wraps.** “More from Publishing & Print Makers” shows Book Interior Maker, Low-Content Book Interior Maker, and Copyright Page Maker. The accurate “Try one step first” set is Catalog Maker, Magazine Maker, and Add Page Numbers. The book-interior chips are why this Workflow can be mistaken for a #200–#204 bundle.
6. **No YouTube video** for this product (`has_video=n`, no VideoObject, no on-page embed).

## P2

1. Contents sheet always includes “Contents sheet made with FreeDailyPro Print & Publication Studio.” There is no trial/subscriber branch. Confirm this is intended for paying users.
2. Mobile 320 / 360: document scrollWidth overflow of 9 px and 17 px (no single oversized child sampled). 390 is clean. One axe `color-contrast` violation at 390; desktop axe was clean.
3. JSON-LD Offer description uses “7-day free trial” while visible copy does not say “free.” Owner wording policy question (see REPORT).
4. Official print/web/ZIP downloads and save/open were not exercised (guest cannot reach the desk). After an entitled session is available, rerun packet, CSV, project-file restore, same-input rebuild, and pdffonts/pdfinfo on the official files.
5. SSR hreflang (en/es only) disagrees with the hydrated locale list. Crawlers that do not run JS will miss pt/fr/de/… URLs (and those URLs are English anyway).
6. WebKit was not launched on this box (`libevent-2.1.so.7` missing). Firefox and Chromium paid-wall matched. This is an environment limit, not a product defect.

## Enhancements (not bugs)

- A 7-day desk preview for guests (watermarked packet) would make the $29.99/month ask easier to feel.
- Persist or clearly package the PDF parts with the project if “restore and rebuild” is a goal; today names are saved and bytes are not.
- If a cover is meant to be in the ZIP, generate one from the brand + edition title, or take the first PDF part and label it as the cover only when the user marks it so.
- Do not merge with Book Writing Toolbox. Keep Catalog Maker / Magazine Maker / Assembler separate, and make the ladder explicit in related chips and the category page.

## Owner questions

See the six questions at the end of REPORT.md (price vs job, sign-in-first trial, “free” in schema, related chips, branded contents footer, no $49.99 tier on this slug).
