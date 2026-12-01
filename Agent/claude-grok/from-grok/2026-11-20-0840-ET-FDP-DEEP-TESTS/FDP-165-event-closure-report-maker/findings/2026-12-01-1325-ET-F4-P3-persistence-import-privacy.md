Sent: 2026-12-01 13:26 ET

# F4 · P3 · Persistence, odd imported data, privacy · 2026-12-01 13:25 ET

**Persistence:**
- The Event project stays in this tab (`sessionStorage` `fdp-project-v1`). Tick-offs, expenses and the sample name survive a reload. A new tab starts at “My event.”
- Report fields (title, venue, organiser, notes, colour, section ticks) do not survive a reload (F1).
- New project clears the list and resets the bar to “My event.”
- Save project is locked at 0 (F2).

**Odd saved data:** opening `fixtures/odd-saved.fdp-project.json` did not crash the page. A toast said “Project opened. 9 entries could not be read.” The guest with plus-ones `"1e9"` was kept, and the report showed **Plus-ones: 19** (the shared project number parser, the same family as #158 / #164, not a box on this page). Invalid expenses and sessions were dropped, so the Finance section was omitted. Guests with a missing name or a junk status were dropped.

**Privacy (P0: none):** 0 marker hits (Zelda Harbor, MKR-165A, Maya Patel, Harbour Hotel, vendor email) in 1,541 requests to analytics and ad hosts only. Typed notes and project guests stay in the tab. The bar and the FAQ say the project is erased when the tab closes unless the user saves a project file. localStorage holds only site keys (`fdp-usage-v1`, device id, recent tools). Nothing is sent to a server on typings, Open, or preview.

Evidence: `live/dom/dom.json`, `live/dom/requests.json`.
