Sent: 2026-12-01 16:38 ET

# F2 — P1: certificates default to today, not the event dates

Official `certificates.pdf` (12,762 bytes, 5 Letter landscape pages, 16:17 ET, America/New_York) says each guest “attended Sample offsite on **December 1, 2026**.” The same sample’s closure report (and Copy text) dates the event **Friday, November 13, 2026 to Saturday, November 14, 2026**.

The Certificates step stores “Date shown” as:

```
Je = (locale) => Intl.DateTimeFormat(locale, { year, month: "long", day: "numeric" }).format(new Date())
```

That is **local today**, not the project’s session dates. At 16:17 ET it is not the #174 UTC-ahead bug (that would still be December 1 until midnight ET). The field is editable and labelled “Date shown”, and the preview uses it. There is no warning that the date is not the event date. The official download used the default.

Five certificates were issued (Maya Patel, Lukas Meyer, Amara Okafor, Haruto Tanaka, Fatima Al-Sayed) and Sofia (invited), Chen (waitlist) and Daniel (declined) were omitted — that filter is correct for the default “coming” group. The date on all five is wrong for the event.

Suggested direction: default to the project’s event dates, or require the date to be entered, and warn if it sits outside the project range. Do not use the word “free” in new copy.
