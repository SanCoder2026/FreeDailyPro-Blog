Sent: 2026-12-06 07:04 ET

Sent: 2026-12-06 07:02 ET

# REPRODUCE — #232 Social Media Asset Formatter

Guest / fresh profile. Do not post to any social network. Do not enter a card.

## R1 — Live tier (PASS)
1. Open https://www.freedailypro.com/tool/social-media-formatter.
2. Strip: “Trial: 10 uses/day · 0 remaining today.” $1 and $4.99 appear; $3 / $9.99 do not.
3. `usage.check`: tier professional, limit 10.

## R2 — This is an image tool, not a text formatter
1. There is a drop zone, no topic/caption field, no Unicode font styles, no character counter.
2. The H1 is “Social Media Asset Formatter.” 14 size cards list pixel dimensions.

## R3 — Generate at 0; Download gated (P1)
1. Remain 0. Upload corpus/test-1600x1200.png (or any photo). Upload does not open the cap dialog.
2. Click Generate 14 Sizes. Previews appear; toast “Generated 14 sizes.” Remain stays 0.
3. Click Download on one card, or Download All as ZIP. Cap dialog: 10 uses, $1, $4.99, “downloading needs a pass.” No file is saved. No new “downloaded” toast.
4. Device on the product context: `ef989494-e10c-4728-b747-262b514033bd`. evidence/after-generate.png, after-individual-download.png.

## R4 — Print guard $1 (a)/(b)
1. `page.pdf` at remain 0.
2. Stylesheet quotes $1 (correct for Professional). sha256 0758b2016d8174c16a3fa9d4e8f4c4ebb478722b1c1eb85e8977b3168062fe57.

## R5 — Official sizes
1. Compare the 14 cards with official/platform-sizes.md and the Help URLs listed there (fetched 2026-12-06).
2. Core IG / X header / LinkedIn banner / YouTube banner & thumb / Facebook cover “loads fastest” sizes match. Gaps as in FIXES #4–#5.

## R6 — YouTube flags (P2)
1. youtube/video-flags.json and contact-sheet.jpg. Do not quote the title, title card, or end card.
2. `video_title_has_free`, `title_card_has_free`, `description_has_free`, `end_card_has_free` are true. No 10/day or prices in the description.

## R7 — /es and overflow (P2)
1. /es: lang=es, H1 and drop-zone English.
2. 320/360 overflow 329/377.

## Not reproduced
Official ZIP/PNG on a remaining use, same-content re-download, typo set (no numeric field), Unicode/caption-limit checks (wrong tool), WebKit / iPhone, Stripe, Google Drive sign-in.
