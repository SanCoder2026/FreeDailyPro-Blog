Sent: 2026-12-01 19:47 ET

# F7 — Keep this summary; do not merge it with #191 or Guest List Tracker

## What this tool is

A Professional counts-and-list tool. It reads Dietary and Access fields from the shared Event project (the same Sample offsite as #177 / #191). A dropdown chooses Confirmed and attended, Everyone except declined, or Every guest. It counts recognised categories (vegan, vegetarian, Jain, pescatarian, halal, kosher, gluten / coeliac, dairy / lactose, nut, peanut, shellfish / fish, egg, soy, sesame), flags safety items, lists Other notes, adds plus-ones to “to feed” without inventing their needs, and builds a food sheet plus a named access list. Outputs: Copy, PDF, CSV. The names checkbox changes the food sheet, Copy and PDF only (F4).

The engine helper `dietaryOps-BtVuUmDq.js` (4,694 B, sha256 `a245490c…`) is byte-identical to the copy used by #191 for special-meal notes.

## Nearby tools (live or sitemap, not assumed)

- Catering Quantity Calculator (#191) is the sister order-quantity calculator. Guides on this page links `/blog/export-dietary-and-access-summary`. That post links `/blog/plan-catering-quantities-from-guest-count`. Keep both. Do not merge. This tool counts needs; #191 sizes portions. #191’s blog still has the P1 “order special meals separately from the general count” wording; this tool’s own FAQ and blog do not.
- Guest List Tracker (#177) is where Diet and Access are typed. This page has no guest editor; it tells the user to fix a note there. Keep both.
- Menu card maker is a design / print tool, not a counts engine.
- PowerPoint accessibility checker is unrelated (slides, not venue access).

No other Event Planning dietary / allergen / special-needs slug was found in TEST-ORDER or the sitemap beside this page and the official blog.

## Completeness (live-verified)

Present: three guest filters, overlap disclosure, safety flags, severe counts, Other notes, plus-ones caveat, named or counts-only food sheet, named access list, Copy / PDF / CSV, FDA allergens note, medical-advice disclaimer.

Not present on this page (confirmed absent): place-card / label print, a full allergen matrix grid, multi-meal or multi-day columns, a venue accessibility checklist beyond the typed Access field, write-back of counts into #191 or #181.

## Recommendation

Keep the standalone Professional summary. Tighten the egg regex (F2), the names/CSV disclosure (F4) and the PDF fonts (F6). Do not merge it into #191 or #177.
