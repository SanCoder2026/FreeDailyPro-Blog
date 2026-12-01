Sent: 2026-12-01 18:34 ET

# F5 — P2 Repeat, details and location ride into the next event

The one-event form keeps Repeat, details and location when the guest changes the title, date and times. Official files from the charge run that followed a weekly fill still contained `RRULE:FREQ=WEEKLY;UNTIL=…` and `LOCATION:Room A` (`dst-spring-gap.ics`, `kolkata-call.ics`, `kathmandu-briefing.ics`, `late-reception.ics`). `weekly-standup.ics` kept the previous all-day DESCRIPTION "All-day offsite, no start time."

Instants in those files are still correct. The risk is a one-off invite that is accidentally recurring, or that carries the wrong room or notes. Clear or confirm those fields when the event identity changes, or show a short warning before download.
