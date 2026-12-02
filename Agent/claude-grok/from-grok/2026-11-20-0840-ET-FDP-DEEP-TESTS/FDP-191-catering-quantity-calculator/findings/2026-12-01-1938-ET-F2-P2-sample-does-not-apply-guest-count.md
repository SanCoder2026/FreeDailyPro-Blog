Sent: 2026-12-01 19:39 ET

# F2 — P2 — Try a sample leaves the 50-person default under a 5-guest project

## What

Try a sample loads Sample offsite (the shared Event project). The special-meals box fills from the confirmed guest list (Vegan 1, Vegetarian 1, Halal 1, Nut allergy 1 (safety)), and the link “Use my guest list (5 confirmed, with plus-ones)” appears. People stays at the form default of 50. Line quantities stay the 50-person seated defaults (55 / 55 / 55 / 83 / 55 / 33 / 132 / 55, 27 bottles).

Clicking the link sets People to 5. Quantities become 6 / 6 / 6 / 9 / 6 / 4 / 14 / 6, bottles 3, which match the independent maths (5 × 1 × 1.1, ceil; bread 8.25 ceil 9; wine 5 × 0.6 × 4 × 1.1 = 13.2, ceil 14). Children are not in this sample; plus-ones are none.

A reload after that click keeps Sample offsite in the tab and resets People to 50. The special-meals list for the five guests remains visible under a 50-person order.

Copy after sample, before the link is clicked, is titled “Sample offsite” with “50 people.”

## Why it matters

A planner who trusts Try a sample, or who reloads and then exports, can send a 50-person order for a 5-guest sample and still see four special meals listed. That is the same class of stale-placeholder issue as #188 / #189, on a calculator whose numbers are meant to be sent to a caterer.

## Suggested fix

When Try a sample (or a reload that still has the project) can see confirmed guests, apply the same People fill that “Use my guest list” already performs, or leave People blank until the link is used and do not show a 50-person order beside those special meals. Persist the applied head count in the tab for the life of the project.

## Evidence

Follow `afterSample.heads` 50, `afterUseGuests.heads` 5, `reload.heads` 50 with `hasSample` true. Screenshots: `live/follow/sample-board.png`, `use-guests.png`.
