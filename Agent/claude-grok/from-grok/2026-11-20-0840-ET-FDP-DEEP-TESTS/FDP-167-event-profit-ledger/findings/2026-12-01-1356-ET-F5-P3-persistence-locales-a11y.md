Sent: 2026-12-01 13:56 ET

# F5 — P3: Persistence of the three boxes, locales, overflow, SEO, no tool video

## Persistence
The Event project (sample or Open) survives a reload in this tab and is empty in a new tab, as the bar and FAQ disclose (`fdp-project-v1` in sessionStorage). **Heads, ticket price and capacity are not stored** and come back empty after reload; per-head falls back to the guest list, and break-even hides until a price is typed again. Odd Open: "15 entries could not be read," no crash (`main` present); a budget planned value `1,5` became $1.50 (the project parser, not F1). Guest-pass key warning is shown with the project bar.

`project.finance` on Open is sanitised to `{taxType:"none", taxRate:null, taxIncluded:false}`. Expense **line amounts were not rewritten** in this run (#163's finance overwrite is **not reproduced** here). This page only reads `expenses`, `budgets` and `guests`.

## Locales, overflow, SEO
hreflang for en, es, pt, fr, de, ja, hi, zh, ko, id + x-default. **`/ar/tool/event-profit-ledger` is 404.** Locale pages are 200 with an English H1 and English form; `html lang` follows the path. Side probe: iPhone-SE-width 329/320 button overflow, plus a 1,200 px iframe (ads or embed; there is no tool video heading). 390 px is iframe-only.

SEO: title, description, canonical, H1, FAQ / SoftwareApplication / Breadcrumb JSON-LD present. **No VideoObject.** OG image is the site default. 0 images missing alt in the side pass.

## Video (check 10 FAIL, check 12 N/A)
No tool walkthrough is embedded. The only YouTube link is the site channel. Do not invent a video to compare.

## Accessibility (axe)
- Desktop 1366×768: `aria-hidden-focus` (serious, `aside`), `color-contrast` (serious, muted text), `label-content-name-mismatch` (serious, `.right-2`), `region` (moderate).
- Pixel 7: `color-contrast` (serious) on muted caption text next to ad slots — a placement/contrast fix only; do not remove ads.

ja desktop is 1,369 px wide at a 1,366 px viewport (3 px overflow).
