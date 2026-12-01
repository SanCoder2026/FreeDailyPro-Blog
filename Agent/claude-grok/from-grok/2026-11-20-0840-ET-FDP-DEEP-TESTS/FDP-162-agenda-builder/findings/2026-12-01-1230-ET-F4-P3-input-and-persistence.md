Sent: 2026-12-01 12:31 ET

# F4 · P3 · Input handling and persistence · 2026-12-01 12:30 ET

- **Reload:** the typed programme, title, subtitle and footer are lost (plain page state). Sessions that come from the project are kept in this tab (`fdp-project-v1` in sessionStorage) until it closes. Brief "form lost on reload": **reproduced for typed mode**.
- **Skipped lines** are listed on the page ("Skipped 2 lines that do not start with a time: "9h30 Accueil", "noon Lunch two""). The French "9h30" and "noon" are not read.
- A 4th "|" field ("… | C extra") is dropped silently. A zero-length session (9:00–9:00) is not flagged.
- **Odd saved data: not reproduced.**
  - In the tab: null start, number title, null day, start 25:99, day 2026-02-30, sessions as an object, missing title → bad entries are dropped silently, and the page keeps working.
  - As a project file: "Project opened. 1 entry could not be read.", and wrong files are refused ("That isn't a FreeDailyPro project file.").
  - Small gap: the tab copy drops entries without telling the user.
