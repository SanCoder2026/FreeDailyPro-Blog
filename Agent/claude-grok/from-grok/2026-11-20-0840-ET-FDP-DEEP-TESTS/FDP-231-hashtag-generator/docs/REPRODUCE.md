Sent: 2026-12-06 06:59 ET

Sent: 2026-12-06 06:56 ET

# REPRODUCE — #231 Hashtag Generator

Guest / fresh profile. Do not post to any social network. Do not enter a card.

## R1 — Live tier (PASS)
1. Open https://www.freedailypro.com/tool/hashtag-generator.
2. Trial strip: “Trial: 10 uses/day · 0 remaining today” (on this box). `$1` and `$4.99` appear; `$3` / `$9.99` do not.
3. `usage.check`: tier professional, limit 10.

## R2 — Instagram 30 vs Help Center 5 (P1)
1. Open the Platform menu. The Instagram option is “Instagram (30 hashtags per post).”
2. Compare official/instagram-help-excerpt.txt from https://help.instagram.com/351460621611097 (fetched 2026-12-06): “You can use up to 5 tags on a post.”

## R3 — YouTube 15 vs Help Center 60 (P1)
1. The YouTube option is “YouTube (15 hashtags per video).” The note in source says all hashtags are ignored above 15.
2. Compare official/youtube-help-excerpt.txt from https://support.google.com/youtube/answer/6390658/: more than 60 are all ignored; up to three appear by the title.

## R4 — दिवाली (P1)
1. Topic: दिवाली. Generate (works at 0 remaining).
2. Expected: `#दिवाली`.
3. Actual: `#दवल`, `#दव`, `#वल`, `#दTips`, … evidence/gen-divali-deva.png.
4. Control: رمضان stays `#رمضان`. café stays `#Café`.

## R5 — Generate at 0; Copy All gated, no false toast (P1 / Copy PASS)
1. Remain 0. Generate “travel photography” — badges appear.
2. Click Copy All. Cap dialog: 10 uses, $1, $4.99. No “Copied!” toast. evidence/copy-after.png.
3. Device on the product context: `6abfe845-ed34-42d3-957d-d43d1175cd30`.

## R6 — Print guard $1 (a)/(b)
1. `page.pdf` or print preview at remain 0.
2. Stylesheet quotes $1 (correct for Professional). sha256 ac822656a04988ecdaf73fde73e34e4a5c209ea609f5ce02d0bbb0531ce70dca.

## R7 — YouTube flags (P2)
1. youtube/video-flags.json and contact-sheet.jpg. Do not quote the title or end card.
2. `video_title_has_free`, `description_has_free`, `end_card_has_free` are true. No 10/day or $1/$4.99 in the description.

## R8 — /es and overflow (P2)
1. /es: lang=es, H1 and Generate in English.
2. 320/360 overflow 329/377.

## Not reproduced
Copy-after-Generate on a remaining use, same-content re-copy, typo set (no count field), WebKit / iPhone, Stripe.
