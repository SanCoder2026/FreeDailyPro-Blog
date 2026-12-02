Sent: 2026-12-01 19:47 ET

# F4 — P2 — Names checkbox and FAQ cover the food sheet only; CSV and the access list always name people

## What

The checkbox is labelled “Include names in the food sheet (needed to label meals, shows allergies per person).” The FAQ answers “Does it show names? Not unless you tick the box. By default the caterer sheet has counts only.” The tip and the official blog say food and access needs are personal, the sheet shows counts by default, and names should go only to the people who serve the food. The blog also lists the CSV columns as Name, Table, Food note, Matched needs, Allergy or intolerance, Access note.

Live:

- With the box off, the food sheet, Copy and official PDF are counts only (plus the sentence “a person can appear more than once”). Official sample PDF 2,280 B, 19:42:42 EST, one Letter page, marked.
- The access list always names people, including on that default PDF (“Amara Okafor (table 2): step-free access”).
- Official `dietary-and-access.csv` with the box off is byte-identical to the file with the box on (248 B, UTF-8 BOM, CRLF) and includes Amara, Fatima, Haruto and Maya, with Amara flagged `nuts` / `yes`.
- The engine always walks `s.people` and `s.access` and writes `a.name`. The checkbox only changes the food-sheet text used by Copy and PDF.

Allergy flags in that CSV are special-category personal data. Lukas Meyer (no food or access note) is omitted, which is reasonable, but anyone with a diet or access note is named regardless of the box.

This page’s blog does not tell readers to subtract special meals from a catering head count (that P1 wording lives on #191’s post, which this blog links). The counts here are need counts, and the FAQ / blog correctly warn that one person can appear in more than one group.

No “allergen-safe,” “halal-compliant” or “kosher-certified” promise was found. The safety badge and “check with kitchen,” plus “Is this medical or legal advice? No,” are the live wording. “safety” concatenates into the chip text as “Nut allergysafety” in `innerText` (F5).

## Why it matters

A planner who leaves the box off, as the first-brief advice says, can still download a CSV (or send the default PDF’s access list) that names people and flags allergies. The FAQ’s short answer is not true of every export.

## Suggested fix

Either honour the checkbox in the CSV (counts-only when it is off; named rows when it is on) or change the FAQ and the checkbox label so every export that includes names is described as such. Keep the default PDF’s access list named only if the venue product intent is to always name those guests, and say so in the FAQ. Do not use the word “free” in any new visible copy.

## Evidence

Official `csv-nonames__dietary-and-access.csv` and `csv-names__dietary-and-access.csv` (byte-identical). Official `pdf-nonames__dietary-and-access-summary.pdf` (named access line, no “By person” list). FAQ in `live/probe/faq.txt`.
