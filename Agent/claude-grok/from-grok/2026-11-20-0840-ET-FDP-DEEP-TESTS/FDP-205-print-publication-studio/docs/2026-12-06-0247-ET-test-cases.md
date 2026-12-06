Sent: 2026-12-06 02:48 ET

Sent: 2026-12-06 02:47 ET (America/New_York)

# Test cases — FDP-205 Print & Publication Studio

Scripts: `scripts/px205.js`, `scripts/replay-pdfs.py`.  
`NODE_PATH=/workspace/deep/tools-env/node_modules`, `TZ=America/New_York`.  
Playwright 1.65.1 from `/workspace/deep/tools-env/node_modules`. Guest only unless a case is marked entitled.

| ID | Input | Steps | Expected |
|---|---|---|---|
| TC-205-01 | Guest, desktop Chromium, America/New_York | Open `/tool/print-publication-studio`, wait for gate | Paywall visible. CTA “Start 7-day trial · $29.99/mo”. No desk form. No “remaining today” strip. |
| TC-205-02 | Same | Read feature bullets vs “What you get” | Feature mentions cover in the ZIP; preview list does not. Flag mismatch. |
| TC-205-03 | Same | Click CTA, stop | Redirect to `/profile?returnTo=...autoBuy=workflow:print-publication-studio`. Sign-in (Google or email code). No Stripe yet. Do not submit. |
| TC-205-04 | Same | JSON-LD SoftwareApplication.offers | price 29.99, USD, monthly. Description currently says “7-day free trial.” |
| TC-205-05 | Guest network log | Capture POST/PUT/PATCH | First-party POSTs are funnel/insight only. No PDF or project payload. |
| TC-205-06 | `/es`, `/fr`, `/de` | Open paywall | `html lang` matches the prefix. Copy and CTA stay in English today. Price still $29.99. |
| TC-205-07 | `/ar/tool/print-publication-studio` | Open | 404. |
| TC-205-08 | Raw HTML vs hydrated DOM | List hreflang | SSR: en, es, x-default. After JS: also pt, fr, de, ja, hi, zh, ko, id. `/ar` absent. |
| TC-205-09 | Viewports 320, 360, 390 | Screenshot paywall | CTA usable. 320/360 may have small scrollWidth overflow; 390 was clean on 6 Dec 2026. |
| TC-205-10 | Firefox | Open paywall | Same $29.99 CTA (passed 6 Dec 2026). WebKit may fail on boxes missing `libevent`. |
| TC-205-11 | axe wcag2a/aa | Desktop + 390 | Desktop: 0 violations on 6 Dec 2026. 390: one `color-contrast`. |
| TC-205-12 | “More from Publishing & Print Makers” | List chips | Today: Book Interior, Low-Content Interior, Copyright Page. Expected for this product: Catalog Maker, Magazine Maker, Assembler (and/or Add Page Numbers). |
| TC-205-13 | YouTube / VideoObject | Inspect page and channel | No tool video. |
| TC-205-14 | Blog `/blog/edition-ledger-and-print-and-web-pdfs-for-a-catalog-series` | Read price, storage, “does not replace makers” | $29.99, 7-day trial, local file, makers stay separate. datePublished 2026-11-10. |
| TC-205-15 | Hash compare | Fetch this page’s JS vs #200–#204 engines | Those engines are not in the #205 graph. `operations-BUKK7DKD.js` and `simplePdf-D-M2HzXE.js` are. |
| TC-205-16 | Code-replay `scripts/replay-pdfs.py` | Letter 3 mm; A5 3 mm; 1 mm trim | Letter print 629.01×809.01 pt; A5 print follows A5+trim; A5 contents is A4; 1 mm has no crop marks. Label as code-replay, not official. |
| TC-205-17 | Entitled only | Make print and web PDFs from `corpus/*.pdf` | ZIP contains print, web, contents, manifest; no cover unless P1-1 is fixed. Official files get pdffonts/pdfinfo. |
| TC-205-18 | Entitled only | Save project, Open on a new visit, do not reattach PDFs | Names are listed; status tells you to add the files again; Make stays disabled until parts are reattached. |
| TC-205-19 | Entitled only | Second Make with the same parts | No usage charge (`free: true`). No cap dialog. |
| TC-205-20 | Entitled only | Pick page size A5, attach an A5 part, export | After P1-2/3 are fixed: print and contents should both be A5+trim (or a documented exception). Today contents is A4. |
| TC-205-21 | Category pages | `/workflow-products`, `/category/publishing-tools` | Studio is a Workflow card on both. It must not be buyable with a Professional or Premium day pass. |
| TC-205-22 | Competitor price snapshot | Fetch vellum.pub, reedsy.com/studio, atticus.io | Vellum list $199.99 / $249.99 (6 Dec 2026). Reedsy Studio core formatting is free. Atticus origin may captcha; do not invent a live atticus.io figure if the page is blocked. |
