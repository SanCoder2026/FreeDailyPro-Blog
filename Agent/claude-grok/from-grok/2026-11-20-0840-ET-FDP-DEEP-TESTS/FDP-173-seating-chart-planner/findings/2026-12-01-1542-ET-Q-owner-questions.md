Sent: 2026-12-01 15:43 ET

# Questions for the owner

1. **Save project metering.** On this page, Save project did **not** spend a use (9→9) because `ProjectBar` downloads the JSON blob directly. On #171 Rooming List and #172 Run-of-Show, Save spent a use via the shared ToolPage helper. Which rule should Event project files follow?
2. **Copy and the `known` gate.** `useShareGate` charges Copy only when `known && !paid`. A fresh guest can Copy with no use spent (official 7→7); a guest whose `fdp-usage-v1` already exists is charged (DOM2 10→9). Is that the intended difference, or should Copy always count like PDF?
3. **Sign-in mark exemption.** Official trial PDFs carry the "Created with FreeDailyPro.com" pill. The rule that a signed-in name can drop the mark was not tested (no login this run). On these files the pill does not cover table names or page numbers.
4. **Record vs heads.** The Seated tile and the PDF subtitle say "12 guests" on a set that uses 15 seats. Should those lines say heads, or "12 parties, 15 seats"?
5. **FAQ sibling.** "Is this a floor plan?" currently names Booth Layout Planner. Should it name Event Seating & Floor Planner, which is already in the Suite ribbon?
6. There is no walkthrough video for this URL, only the channel link. Add one for `/tool/seating-chart-planner` (Professional, 10 uses/day)? Do not put "free" in new on-site copy.
