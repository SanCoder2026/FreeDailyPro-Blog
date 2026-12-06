Sent: 2026-12-06 02:48 ET

Sent: 2026-12-06 02:47 ET (America/New_York)

# REPRODUCE — FDP-205 Print & Publication Studio

Guest / fresh profile only. Playwright: `serviceWorkers: 'block'`, `timezoneId: 'America/New_York'`. Do not open Admin, do not pay, do not enter an email or card, do not click ads. Box clock may be UTC; prefix times with `TZ=America/New_York date`.

Scripts: `NODE_PATH=/workspace/deep/tools-env/node_modules node scripts/px205.js` then `python3 scripts/replay-pdfs.py`.

## P1-1 — Cover promised, not packed

1. Open https://www.freedailypro.com/tool/print-publication-studio as a guest.
2. Read the paywall feature “Issue packet ZIP: both PDFs, cover and contents sheet, and a manifest with checksums.”
3. Read “What you get before you pay”: `issue-packet.zip: print PDF, web PDF, contents sheet and a manifest with checksums` (no cover).
4. In `src/PrintPublicationStudio-CRe1k5sd.pretty.js`, function `oe()`, the `Me(...)` file list is `i.print`, `i.web`, `i.contents` only.
5. Expected: feature text matches the builder. Actual: cover is claimed on the card and missing from the builder and the preview list.

## P1-2 / P1-3 — Page size and A5 contents paper

1. Read `Ge()`: print page size is `sourceWidth + 2*trim` by `sourceHeight + 2*trim`.
2. Read `Qe()`: `paper: a.pageSize === "a4" || a.pageSize === "a5" ? "a4" : "letter"`, and the sentence uses `B[a.pageSize].label`.
3. Run `python3 scripts/replay-pdfs.py`.
4. `official/code-replay/hearth-rail-spring-2026-print.pdf` is 629.01 × 809.01 pt (Letter + 3 mm), as expected.
5. `official/code-replay/a5-claimed-print.pdf` is 436.54 × 612.28 pt (A5 + 3 mm), following the source, not a dropdown.
6. `official/code-replay/a5-claimed-contents.pdf` is 595.28 × 841.89 pt (A4) and still says “Print size: A5 plus 3 mm trim margin.”
7. Official UI confirmation is UNVERIFIED-GATED until an entitled session can press “Make print and web PDFs.”

## P1-4 — Locales and `/ar`

1. Curl or open `/tool/print-publication-studio` and list raw `<link rel="alternate" hreflang>`. Observed: en, es, x-default only.
2. Open `/es/tool/print-publication-studio`, `/fr/tool/print-publication-studio`, `/de/tool/print-publication-studio`. `html lang` is es/fr/de. Title, H1, paywall, and CTA stay in English. Screenshots: `evidence/locale-es.png`, `locale-fr.png`, `locale-de.png`.
3. Open `/ar/tool/print-publication-studio`. HTTP 404, “Hmm, we couldn't find that page.” `evidence/locale-ar.png`.

## P1-5 — Related chips

1. On the English tool page, scroll to “More from Publishing & Print Makers.”
2. Observed chips (6 Dec 2026): Book Interior Maker, Low-Content Book Interior Maker, Copyright Page Maker.
3. Compare with “Try one step first”: Catalog Maker, Magazine Maker, Add Page Numbers.
4. Confirm the live JS asset list does not include `BookInteriorMaker-*`, `LowContentInteriorMaker-*`, or `CopyrightPageMaker-*`.

## P1-6 — No YouTube

1. Page has no VideoObject, no tool iframe, `has_video=n` in tools.csv.
2. Channel search on @freedailypro for this product name returned no matching title (6 Dec 2026).

## Payment / gating (stop at sign-in)

1. Guest load. Wait until “Checking your access” clears. Screenshot `evidence/desktop-paywall.png`.
2. Confirm CTA “Start 7-day trial · $29.99/mo”, no desk form, terms mention “No trial uses and no day pass.”
3. Click `[data-testid=workflow-subscribe]`.
4. Land on `/profile?returnTo=/tool/print-publication-studio?autoBuy=workflow:print-publication-studio`.
5. Screenshot `evidence/subscribe-stopped.png`. Stop. Do not enter an email, do not continue with Google, do not open Stripe.

## Privacy

1. Record POST/PUT/PATCH during the guest session (`now/run.json` → `privacy.posts`).
2. First-party POSTs should be funnel/insight only. No project JSON, no PDF bodies. Do not complete sign-in.

## #200–#204 analogues (expect N/A)

There is no ISBN field, no trial-badge path on print/web, no usage pool, no Shunn/DOCX import, no 6×9 trim list. Do not file those as regressions on this slug unless a later entitled build actually embeds those engines (compare hashes in REPORT.md).

## Entitled follow-up (when a signed-in trial is available)

Do not start this from a guest run. After the owner is signed in and entitled:

1. Create a series, add an edition, attach `corpus/cover-letter-2p.pdf` and `corpus/spreads-letter-3p.pdf`, Make print and web PDFs.
2. Confirm the ZIP has no cover file; measure print page size; try A5 parts with page size A5 and open the contents sheet.
3. Save the project, reload, Open the JSON, confirm the “add the files again” status, reattach, rebuild.
4. Same-input second Make should not hit a usage cap (expected `free: true`).
5. Run `pdfinfo` / `pdffonts` on the official PDFs. Do not treat code-replay hashes as official.
