Sent: 2026-12-01 19:39 ET

# F5 — P2 — Mobile overflow, English-only locale pages, hero omits “Professional,” “Ads-free” pass wording

## What

Horizontal overflow is 9 px at 320 CSS pixels (scroll width 329) and 17 px at 360 (scroll width 377). None at 390. This matches #188–#190.

Locale prefixes `/es`, `/fr`, `/de`, `/pt` and `/ja` return 200 with `lang` set, but the title and H1 stay English (“Catering Calculator: Food and Drink to Order | FreeDailyPro” / “Catering Quantity Calculator”). `/ar` is 404.

The hero strip shows “Trial: 10 uses/day,” then “Ads-free unlimited usage, $1 day pass” and “Ads-free unlimited usage, $4.99 monthly pass.” It never labels the tool as a Professional tool. A naive “Professional” regex on the page is a false positive from the footer “Professional Tools” link. The same “Ads-free” wording appeared on #190.

## Why it matters

Small phones clip the form. Locale URLs look translated and are not. The strip sells the passes without naming the tier, and “Ads-free” is a phrasing the owner has already flagged on siblings.

## Suggested fix

Tighten the form at 320 / 360 so nothing overflows. Keep locale prefixes only if the chrome and the form are translated, or do not advertise those URLs. Add a visible “Professional” chip next to the 10-uses trial line. If the pass line is rewritten, do not use the word “free” in the new visible copy.

## Evidence

Follow `overflow`, `locales`, `ar`. Hero screenshots `live/probe/open.png`, `analysis/open-mid.png`. Ctrl+P text also shows the “Ads-free” lines.
