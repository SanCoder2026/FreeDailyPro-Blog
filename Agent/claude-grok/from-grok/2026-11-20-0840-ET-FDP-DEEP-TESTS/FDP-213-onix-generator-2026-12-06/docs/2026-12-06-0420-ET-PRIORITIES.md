Sent: 2026-12-06 04:20 ET (America/New_York)

# FDP-213 priorities — ONIX Metadata Generator

## P0

None confirmed.

## P1

1. **979-0 ISMN accepted as ISBN-13 / ProductIDType 15.** Live and engine: `9790123456785` builds XML with type 15 and type 03, and the checks panel says “The required fields are valid.” Official EDItEUR Codelists Issue 75, list 5 (https://ns.editeur.org/onix/en/5, fetched 6 Dec 2026): ISBN-13 (code 15) is “13 digits starting 978 or 9791–9799”; ISMN-13 (code 25) is “starting 9790.” The 3.0.8 XSD does not enforce that prefix, so schema validation alone will not catch it. Fix `validateIsbn13` in `onixGenerator.ts` (it does not import `analyzeIsbn` / `isbnChecker.ts`). Same defect class as #208. Also update the FAQ “How is the ISBN-13 checked?” which currently says “starting with 978 or 979.”
2. **Ctrl+P at 0 remaining is not capped**, and the shared ToolPage print-guard quotes **$1**, not this tier’s **$3**. Confirmed with a Playwright print-media PDF whose only extractable text is: “Today's trial uses are used up. Get a $1 day pass at freedailypro.com to print this.” Copy XML and Download .xml already cap correctly with $3 / $9.99. This is a defect, not an owner question.

## P2

3. JSON-LD SoftwareApplication Offer is $9.99/month only. Add the $3 Day Pass and the 2 uses/day trial, and add VideoObject for `ihQfbYIUolw` (or embed / link the walkthrough on the page).
4. tools.csv lists output types `EPUB;XML` (live is XML only) and `has_video` = n (the walkthrough exists). Correct the catalog row.
5. YouTube description states “2 trial uses every day” (accurate) but does not mention the $3 Day Pass or $9.99 monthly price.
6. axe color-contrast on the green “The required fields are valid.” line (desktop 1 node; 390 px 6 nodes).
7. `/es` and `/fr` keep an English H1 and English body. ( `/ar` 404 is expected — not in hreflang.)
8. Mobile: 9 px overflow at 320 and 17 px at 360 (chrome / Feedback), 390 clean.
9. Completeness enhancements (not defects of the default happy path): no in-product XSD/RNG or partner-profile check (the FAQ already discloses this); no short-tag form; no ONIX 3.1; NotificationType is fixed at 03; no Measure / physical trim; limited sales-rights; single-title only. These are the gap versus Eloquence / ONIXEDIT.
10. Owner question (not a code defect): does the current depth — a real, XSD-valid 3.0 reference generator with check-digit, dates, multi-price/contributor, escaping, and a live preview, minus the 979-0 hole and the missing in-tool schema check — stay on the Premium $3 / $9.99 tier?

## Do not raise

- Download after Generate in the same visit is unmetered and intended.
- XML downloads are not trial-marked (only PDF/images are). That is intended for a feed.
- 501… EAN is already rejected.
- `1e9` / `4.200` / `10-20` / `49,99` / `-1` / `0` are already rejected as prices.
- ExtentType 00 is correct (“Main content page count,” list 23 Issue 75).
