Sent: 2026-12-01 19:56 ET

# F5 — P2 — Mobile overflow and English-only locale pages

## What

Horizontal overflow is 9 px at 320 CSS pixels (scroll width 329) and 17 px at 360 (scroll width 377). None at 390. This matches #188–#192.

Locale prefixes `/es`, `/fr`, `/de`, `/pt` and `/ja` return 200 with `lang` set, but the title and H1 stay English. `/ar` is 404.

The hero on this Premium Application does show a Premium badge and the line “Premium application · 2 trial uses a day · $3 day pass or $9.99 a month,” plus “Part of Event Suite.” The trial strip itself is “Day pass $3” / “Monthly $9.99,” not the “Ads-free unlimited usage” phrase seen on recent Professional tools. The first probe also listed a compact “Ad-free: $3 day pass · $9.99/month” control in the header. The official blog names the Premium Application and 10-not-2? No, it correctly says 2 trial uses, but omits $3 / $9.99.

## Why it matters

Small phones clip the layout. Locale URLs look translated and are not. Pricing on the live hero is clearer than the blog.

## Suggested fix

Tighten the layout at 320 / 360. Keep locale prefixes only if the chrome and the form are translated. If the compact “Ad-free” header line is rewritten, do not use the word “free” in the new visible copy.

## Evidence

Follow `overflow`, `locales`, `ar`. Hero in `live/probe/main-open.txt` and `live/follow/follow.json` `hero`.
