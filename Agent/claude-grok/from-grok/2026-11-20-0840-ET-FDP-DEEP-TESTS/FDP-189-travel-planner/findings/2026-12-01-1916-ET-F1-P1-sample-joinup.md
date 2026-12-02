Sent: 2026-12-01 19:16 ET

# F1 P1 — After Try a sample, itinerary, budget and packing stay on standalone defaults

Severity: P1. An official itinerary PDF (and the live budget and packing views) describe a generic personal trip, not the Sample offsite the user just loaded. That file can be printed or handed to travellers.

## What is right

Arrivals and departures reads the Event project guest stays. The official `arrivals-departures.pdf` is titled “Sample offsite: arrivals and departures,” 4 arrivals and 4 departures:

- 2026-11-12 arriving (Thursday): Amara Okafor, Contoso; Fatima Al-Sayed, Northwind; Lukas Meyer, Northwind; Maya Patel, Northwind.
- 2026-11-13 leaving (Friday): Amara Okafor.
- 2026-11-14 leaving (Saturday): Fatima, Lukas, Maya.

Those dates match the sample guest arrival/departure fields. Declined guests are omitted. Weekdays checked independently. Flight times are empty in the sample (“Time not set”), which is honest.

## What is wrong

After the same sample click:

- Official `my-trip.pdf` (remain 1→0) is titled **My Trip**, Day 1 “Arrival & Check-in / Flight lands, settle into hotel, explore nearby area,” Day 2 “Sightseeing Day.” No Sample offsite name, no Harbour Hotel, no 13–14 November sessions, no dates. Suggested filename `my-trip.pdf`.
- Travel budget stays at 7 days, 1 traveler, default categories totaling $2,220 (Lodging $120/day whole group, and so on), not a 2–3 day event with four travellers.
- Packing list stays on the **Beach** type (swimsuit, sunscreen, flip-flops, beach towel) after a November corporate offsite. A Business type exists and is not selected.

The itinerary, budget and packing engines do not call `useProject`. They keep their own keys (`fdp-itinerary-days-v1`, `fdp-budget-cats-v2`, `fdp-packing-list-v2`). Only ArrivalsDeparturesBoard reads `guests`. Time zones open as a live New York → London converter (From matches the project zone America/New_York; London is a generic To). They do not list the offsite sessions.

The FAQ and JSON-LD both say: “Every step works on the same project in your browser tab, so you enter things once.” “Try a sample” is also described as filling the project with an example event. Arrivals honours that; the other three planning steps do not.

Same class as #188 F1 (official banner still Grand Opening after Sample offsite).

## Suggested direction (no “free” wording)

Wire itinerary days from the project name, start date and sessions; set budget trip length and traveler count from event dates and guests who need a stay; prefer the Business packing type when the sample or project is an offsite, or start empty. Soften the FAQ until those steps actually read the project, for example: “Arrivals uses the guest list on this project. The itinerary, travel budget and packing list start from their own defaults — replace them for this event.”
