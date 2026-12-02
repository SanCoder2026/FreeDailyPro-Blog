Sent: 2026-12-01 19:39 ET

# F4 — P1 — FAQ and official blog tell planners to treat special meals as extra; the engine already includes them

## What

The live special-meals box, after Sample offsite, says: “These are part of the main count above. Tell the caterer so they are made separately.” The engine agrees: People 50 still yields 55 mains when four special meals are listed. The four lines (Vegan, Vegetarian, Halal, Nut allergy (safety)) are a kitchen note, not an added head count, and they are not subtracted either.

The on-page FAQ also says: “order the special meals from your guest list separately from the general count.”

The official blog `/blog/plan-catering-quantities-from-guest-count` (26 October 2026), linked from Guides, says special meals “should be ordered separately from the general count,” and lists as a common mistake: “Ordering general mains without subtracting special-diet plates that were already counted in the head count.” A later step repeats “List special meals separately for the kitchen.”

A planner who follows the FAQ or the blog can reduce People, or cut mains, by the special-meal total and under-order. The box and the maths do the opposite: keep the full head count and flag those plates inside it.

The same blog also:

- Writes “gluten-open” twice where it means gluten-free.
- Describes a 120-person Chicago standing reception (2.5 h, 60% alcohol, 10% margin) but gives no numeric results. The live tool and `math191.py` agree on canapés 1386, sweet bites 231, water 69 litres, soft drinks 47 litres, wine 278 drinks, about 56 bottles.
- Says “Trial usage follows site rules… (10 trial usages, then day pass or monthly options when relevant).” It never says Professional and never names $1 or $4.99.
- Does not claim the tool is a Premium tool (no Premium mislabel on this post).

`/blog/catering-quantity-calculator` is 404. The official slug is the one above and is wired from Guides, next to the Dietary Access Summary post.

Independent published catering rules of thumb were not fetched in this run; treat any outside ranges as an unverified reference. The page’s own stated factors (and the FAQ’s 100-person example: 110 starters, 165 bread rolls) match the engine.

## Why it matters

This is a calculator whose output is meant to become a catering order. Wording that invites a planner to subtract special plates from a total that already includes them is an under-order risk (P1), even though the arithmetic in the tool is consistent with the on-page box.

## Suggested fix

Align FAQ and blog with the box and the engine: special meals are a split of the head count, not an extra order and not something to subtract. If the product intent is the opposite, change the engine and the box together and say so in one place. While editing the post, replace “gluten-open” with “gluten-free,” add the 120-person numbers (or drop the worked-example promise), and name the Professional pool and the $1 / $4.99 passes. Do not use the word “free” in new visible copy.

## Evidence

On-page box text in follow `afterSample.special`. FAQ line in `live/probe/faq.txt`. Blog text in `analysis/blog-plan-catering.txt`. Matrix row `blog-120-reception` matches `math191.py`.
