Sent: 2026-12-01 12:31 ET

# F1 · P1 · 12-hour times without am/pm are printed as night times and moved to the top; after-midnight items lead the day · 2026-12-01 12:30 ET

**Verified in a real downloaded PDF** (12:20:55 ET, `live/charge/real-dl1-programme.pdf`: 01:30 Afternoon panel, 01:30 pm-2 Panel two, 03:00 Close, then 09:00 – 09:30 Welcome …, and 23:00 – 01:00 Late party last), and on the on-page preview, which is built by the same code as the download (`live/dom/preview-image.jpg`). Also checked in sim-module (the site's own parser and PDF builder, `live/sim/twelve-hour.pdf`, `midnight.pdf`) and independently (`analysis/independent-check.json`).

**What happens:** a time without am/pm is read as 24-hour. The builder then sorts the day by time, with no warning.

| typed line | printed | a person meant |
|---|---|---|
| `1:30 Afternoon panel` | **01:30** Afternoon panel, **moved to the top of the day** | 13:30 |
| `1:30-2:30 Afternoon talk` | **01:30 – 02:30** | 13:30 – 14:30 |
| `1:30 pm-2 Panel two` | **01:30**, with the title **"pm-2 Panel two"** | 13:30 – 14:00 "Panel two" |
| `3:00 Close` | **03:00**, second line of the programme | 15:00 |
| `21:00-23:00 Dinner`, `23:00-01:00 Late party`, `00:30-02:00 After party` (31 Dec) | After party at **00:30 printed first**, above Dinner | the after-party comes last (it is the next morning) |
| `23:00-01:00 Late party` | red alert "ends before it starts … Fix the time before you print" | a valid past-midnight session |

On the real page (dom), the typed programme from 09:00 to 15:00 in 12-hour style printed in this order:
- 01:30 Afternoon panel
- 01:30 pm-2 Panel two
- 03:00 Close
- 09:00 – 09:30 Welcome …

The page showed no alert for these lines, only for the 23:00–01:00 line and the room clash.

**What is right:** "9-10am" → 09:00–10:00; "11-1pm" → 11:00–13:00 (start am inferred); "11:30-12:30 pm", "12 pm" → 12:00, "12am" → 00:00, "7 p.m." → 19:00; 24-hour input is exact; the en dash and "to" both work. The tool does not compute durations, end times or totals; times print as typed.

**Why P1:** a printed agenda with the afternoon at 01:30 at the top is a wrong time on a document handed to guests. US users type "1:30" for the afternoon all the time.

**Fix (Intent / Outcome):**
- when a day has 12-hour-style times without am/pm (any time from 1:00 to 7:59 after a later morning item), ask "1:30 pm?" or read it as pm and show it;
- never take "pm-2" into the title;
- keep the typed order when the times wrap past midnight, or treat 00:00–05:59 after a late item as the next morning, printed last;
- do not call 23:00–01:00 an error.
