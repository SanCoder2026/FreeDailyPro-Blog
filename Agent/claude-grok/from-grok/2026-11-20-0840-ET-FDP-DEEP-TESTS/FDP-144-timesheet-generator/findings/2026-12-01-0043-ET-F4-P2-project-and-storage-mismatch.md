Sent: 2026-12-01 00:44 ET

# F4 · P2 · Project and storage story doesn't match the page — 2026-12-01 00:43 ET

- **Inputs are lost on reload.** Names, rate and title typed in, then reloaded in the same tab: all empty (side.json `afterReload`; title back to "Timesheet"). They are React state only; sessionStorage holds `fdp-project-v1` (the event project), not the timesheet.
- **The page says otherwise:**
  - "Project: My event. Kept in this tab only, then erased."
  - FAQ: "the project is erased when you close the tab unless you save the project file."
  - But the project file (code: useProject `A()`/`Ee()`) holds name, currency, locale, timeZone, paper, passKey and data lists (guests etc.), and none of the timesheet inputs. Saving it is also locked at 0 uses (F1). The file contents were not seen live (rerun row).
- **Currency and locale come only from a project file.** The rate label reads "(optional, USD)" and there is no control on the page. P1 (EUR/de-DE), P2 (JPY/ja-JP) and P3 (SAR/ar-SA) worked only by opening a crafted file.
- **A bad currency is replaced silently.** P4 (`"currency":"EURO","locale":"zz_bad"`) → "Project opened", label USD, pay $400.00, no warning.
- **"Try a sample"** loads an event ("Sample offsite", 7 guests) and leaves the timesheet empty ("0 sheets") until "Use names from my guest list (7)" is pressed.
- **Off-topic warning on this page:** "The saved file includes a pass key: the secret that signs the QR codes on guest passes… share it only with people you trust with your door." The saved file also includes the browser time zone.
- Pass: nothing about the timesheet is stored in localStorage, IndexedDB or the cache (leak probe), and a new tab starts empty.

**Fix:** keep the timesheet inputs in the tab's project (and the file), or label them "not kept: download the PDF before leaving". Add Currency and Locale selects. Warn on invalid file values. Make the sample fill a timesheet. Show the pass-key note only where passes are used.
