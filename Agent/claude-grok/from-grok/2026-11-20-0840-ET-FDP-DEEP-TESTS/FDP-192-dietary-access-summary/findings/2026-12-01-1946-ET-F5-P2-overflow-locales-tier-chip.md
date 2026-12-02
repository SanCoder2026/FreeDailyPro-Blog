Sent: 2026-12-01 19:47 ET

# F5 — P2 — Mobile overflow, English-only locale pages, hero omits “Professional,” “Ads-free” pass wording, “allergysafety” chip text

## What

Horizontal overflow is 9 px at 320 CSS pixels (scroll width 329) and 17 px at 360 (scroll width 377). None at 390. This matches #188–#191.

Locale prefixes `/es`, `/fr`, `/de`, `/pt` and `/ja` return 200 with `lang` set, but the title and H1 stay English (“Dietary and Access Summary - Caterer Counts and Allergies”). `/ar` is 404.

The hero strip shows “Trial: 10 uses/day,” then “Ads-free unlimited usage, $1 day pass” and “Ads-free unlimited usage, $4.99 monthly pass.” It never labels the tool as a Professional tool. The official blog does say “Professional Tool” and “10 trial uses,” but omits $1 / $4.99.

The safety badge is a separate span, so visible layout has a gap, but `innerText` (and therefore some copy / accessibility trees) concatenates it as “Nut allergysafety,” “Gluten-free / coeliacsafety,” “Egg-freesafety.” Ctrl+P text sometimes shows a space (“Nut allergy safety”).

## Why it matters

Small phones clip the form. Locale URLs look translated and are not. The strip sells the passes without naming the tier. A screen reader can announce “Nut allergysafety.”

## Suggested fix

Tighten the form at 320 / 360. Keep locale prefixes only if the chrome and the form are translated. Add a visible “Professional” chip next to the 10-uses trial line. If the pass line is rewritten, do not use the word “free” in the new visible copy. Put a space or a pause before the “safety” badge in the accessible name.

## Evidence

Follow `overflow`, `locales`, `ar`. Sample board text “Nut allergysafety.” Hero screenshots `live/probe/open.png`.
