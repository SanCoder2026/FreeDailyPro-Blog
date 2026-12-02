Sent: 2026-12-01 19:47 ET

# F2 — P1 — “eggplant” and “no eggplant” are counted as Egg-free (safety)

## What

`dietaryOps-BtVuUmDq.js` matches egg with `/\begg/i` (no end word boundary). “eggplant” and “no eggplant” both match. Live, after a patched project with those two confirmed guests (and others), the cards and the food sheet showed Egg-free: 2 (safety, check with kitchen). The official edge CSV flags both rows `egg` / `yes` under Allergy or intolerance. The official edge PDF repeats “Egg-free: 2 (safety, check with kitchen).”

Independent `math192.py` predicted the same match before the live patch.

The FAQ and official blog say common needs such as egg allergies are counted automatically and that safety items should be confirmed with the kitchen. They do not mention this false positive. Coconut correctly does not match Nut allergy (`coconut` has no word boundary before `nut`). “eats eggs” is correctly treated as neutral.

The same split-on-slash rule that the blog documents for “severe peanut allergy, carries EpiPen” also splits `</script>` into two Other-note lines. Notes that use a slash (and/or, dates) can be similarly broken.

A plus-ones value of the string `"1e9"` survived reload as `19` (apparent clamp) and added 19 to “Guests to feed.” Strings `4.200`, `49,99` and `7.5` were dropped (`plusOnes` null). That inflation is a project-field issue that this summary will print if the value lands in the shared Event project (R4).

## Why it matters

A wrong dietary or allergen count on a sheet handed to a caterer is an order-risk (P1). Two invented egg-free / allergy-flagged guests can change what the kitchen prepares or withholds.

## Suggested fix

Give every allergen pattern start and end word boundaries, and reject embeddings such as “eggplant.” Add a regression test for “eggplant,” “no eggplant,” “scramble,” and “veggie.” Consider not splitting on `/` inside a single need, or only splitting on the documented separators when they are surrounded by spaces. Do not use the word “free” in any new visible copy (the existing “Egg-free” / “Gluten-free” category labels can stay).

## Evidence

`analysis/math192-out.txt` (edge case). Live `live/follow/caterer-edge.txt`, official `csv-edge__dietary-and-access.csv` and `pdf-edge__dietary-and-access-summary.pdf`. Saved project shows `K Plus 1e9` with `plusOnes: 19`.
