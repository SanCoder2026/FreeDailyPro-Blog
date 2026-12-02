Sent: 2026-12-01 20:30 ET

# F2 — P2 sample, project join-up, and completeness

## Sample and guest list

Try a sample switches the project to **Sample offsite** and does not spend a use. It does **not** put the eight guests into the name box (fresh load stays at 0 entries; a list already typed is left stale). “Use my guest list (8)” then pastes:

Maya Patel, Lukas Meyer, Amara Okafor, Haruto Tanaka, Sofia Rossi (invited), Chen Wei (waitlist), Fatima Al-Sayed, Daniel Smith (**declined**).

All statuses are included. There is no filter for confirmed only. Exhibitors from #195 are not read (live: “Exhibitor Co” was not added; the button is guests only).

## Persistence

The name list and the draw record live in React state plus a `useRef` map of discarded timestamps. They are not written to `fdp-project-v1`. Reload in the same tab keeps Sample offsite and “Use my guest list (8)” and clears the names and the result.

Save project (`My-event.fdp-project.json` in this run, 1 use) stores an empty Event project (`guests`, `sessions`, `vendors`, `quotes`, `expenses`, `rooms`, `tasks`, `budgets`, `exhibitors` all `[]`). No raffle names, no winners, no SHA-256. The pass-key warning on the bar is still accurate for guest passes, but it is not about this draw.

## Completeness (live-verified)

Present: paste list, guest-list hook, dedupe (case-insensitive after trim), extra tickets (`Ana x3` or `Ana, 3`), winners and backups without replacement, on-screen record (draw number, discarded times, local + UTC timestamps, entry/ticket counts, SHA-256, method, honest “no seed” line), Copy, Download CSV, Sample, project bar.

Not present on this page (checked, not assumed): CSV import of names, exclusion list, social-comment import, countdown or draw animation, winner certificate, official-rules template, a seed that a third party can replay, writing the winner back to the guest or exhibitor list. Blog “Guest List Tracker” (`/tool/guest-list-tracker`) is a live 200; Certificate Maker is linked from the official guide, not from this page’s “More from Trade Show” row.

The official guide’s 180-entry worked example is a stage story (3 winners, 5 backups, award Backup 1 when winner 2 is absent). There is no published numeric total to recompute.
