Sent: 2026-12-01 04:42 ET

# F6 (P3): file names and page wording vs the build 2026-12-01 04:42 ET

| page says ("What you get before you pay") | the Desk downloads (code + sim-module) |
|---|---|
| onboarding-packet.zip | `<name>-onboarding.zip` (01-welcome-letter, 02-offer-letter, 03-onboarding-checklist, 04-timesheet, manifest.json/csv) |
| roster.csv and documents-log.csv | `roster.csv` and **`issued-documents.csv`** |
| `<name>.fdp-hr-desk.json` | same ✔ |
| desk-log.csv | **`hr-activity-log.csv`** |
| "forms list" in the packet | the checklist names the I-9 and W-4; there is no separate forms list |
| "How to use": "press … Build onboarding packet" | the button says "Onboarding packet (ZIP)" |

Also:
- The issued CSV writes negative amounts as text (`'-116.65`), which is the shared escaper reproduced from #149.
- Formula-like names and titles are escaped (`'=HYPERLINK(…)`, `'+cmd`, `'@SUM`, `'-2+3`) ✔. No formula-injection P1.
- Per-document names keep Unicode employee names ✔. Save project strips non-Latin characters from the project name (`z()`), which is reproduced from #149.

Letter wording: the offer letter says "as a ${type} employee", which gives "as a **contract employee**" (a contractor called an employee; see Q2) and "as a **intern** employee" (grammar).
