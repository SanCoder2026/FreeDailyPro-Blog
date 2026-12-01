Sent: 2026-12-01 13:10 ET

# F4 · P3 · Persistence, import wording, and odd saved data · 2026-12-01 13:08 ET

- **Reload:** tasks, tick-offs, owners and due dates are kept in this tab's project (`fdp-project-v1`). A new tab starts empty, as the bar says.
- **The Event date box is not in the project.** After reload it goes back to today + 90 days (2027-03-01 in America/New_York). Already-computed due dates are unchanged, but "Add these tasks" would use the reset date.
- **Import:** "4 tasks imported, 2 warnings." A US date `06/12/2027` and 29 Feb 2027 leave the due date **blank**; the row is kept. The FAQ says "Rows with a problem are skipped and listed." The list of warnings is shown; the rows are not skipped.
- **Odd saved data: no crash.** Null titles and impossible dates are dropped; a tasks object becomes an empty list. Older `fdp-event-checklist-done-v1` keys are brought over as a dated Wedding list with those titles already ticked.
- **New project** asks, inline: "Start a new empty project? The open one is cleared unless you saved it." Start new clears the list and resets the bar to "My event."
