Sent: 2026-12-01 10:02 ET

# F3 · P3 · Everything typed is lost on reload, and there is no save or backup · 2026-12-01 10:01 ET

- dom: after filling all 9 fields, a reload brings back an empty form; nothing is kept in localStorage, sessionStorage or cookies (good for privacy), and there is no Save / Back up / Restore.
- The blog says so ("The page does not keep what you type once you leave it, so save the PDF before closing the tab"); the page itself does not.
- A long description is the most valuable part of a disclosure and the one most likely to be lost.

**Fix (suggested):** keep the draft in this tab (sessionStorage, as Business Plan Builder does) and say so on the page; optionally a Back up file. Do not gate the backup (see #158 F3).
