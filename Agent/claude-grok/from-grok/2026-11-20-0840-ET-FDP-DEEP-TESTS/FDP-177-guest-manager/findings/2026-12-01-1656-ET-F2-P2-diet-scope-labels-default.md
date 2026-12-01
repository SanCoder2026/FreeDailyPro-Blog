Sent: 2026-12-01 16:57 ET

# F2 — P2: Diet tile scope, labels default, completeness

## Diet notes include invited guests

Live: Sofia Rossi is Invited. Opening Details and setting Dietary to `gluten-free` raised **Diet notes from 4 to 5**. People coming stayed 5. The same-JS #168 finding is reproduced here: Diet notes (and Need a room, when set) count every row with a note, including Invited / Waitlist / Declined, and they do not include plus-ones. The guest-list tip still points a hotel or caterer at those tiles.

Needs step (Dietary and Access Summary, same JS as #176): default “Confirmed and attended guests” is the better scope (sample: 5 to feed, 4 with food needs, 1 access). That step can be right while the Guest list tiles are not.

## Labels do not start from the project

Label Sheet Maker (`LabelSheetMaker-gNz4s9Ot.js`, same as #153 and #175) sits at step 4. The textarea starts **empty** (placeholder is the standalone Priya Sharma / Alex Johnson demo). The user must click **Use guest names from my project (N)**. That fill drops Declined only (7 of 8 sample names: name, organisation, table as blocks) even though the button count includes declined. Copies of each uses `.replace(/\D/g, "")` with no 3-digit cap: live `4.200` became **4200**.

A labels PDF was not downloaded (uses already spent). Default Make would not print the event guests unless the button is clicked.

## Completeness

The Premium pack joins list, needs, badges with QR, labels and an offline door check. Still no public RSVP link, no email-invite step on this guest page, and no seating step (that is Seating Chart Planner / #180). “When not to use it” correctly points live ticket sales and multi-device staff apps elsewhere. Event Suite mail tools exist in ProjectBar code for signed-in workflows; they were not shown to a guest on this run (not claimed missing from the signed-in product).

Suggested direction: make Diet notes / Need a room match the coming-guest rule, or say clearly that they count every row. Prefill labels from the project guests when this step is opened inside Guest Manager. Do not use the word “free” in new copy.
