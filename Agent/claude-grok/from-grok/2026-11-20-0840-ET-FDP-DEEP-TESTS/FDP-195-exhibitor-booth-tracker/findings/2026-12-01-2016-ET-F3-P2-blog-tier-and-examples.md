Sent: 2026-12-01 20:17 ET

# F3 — P2 official blog: wrong tier, omitted prices, correct worked example

**Result:** reproduced.

Official post: `/blog/track-exhibitor-booths-fees-and-payments` (28 October 2026, 200). Linked from Guides (with the Booth Manager pack post). `/blog/exhibitor-booth-tracker` and `/blog/exhibitor-tracker` are 404 (not official slugs).

Inaccuracies:

- “Exhibitor Booth Tracker is a **Premium Application**, with **2 trial uses a day** before a day pass or plan applies.” Live is a **Professional Tool**, **10** uses a day, **$1** day pass or **$4.99** / month (hero, cap dialog, JSON-LD $4.99/mo, TEST-ORDER). The post never names $1 or $4.99.
- “Copy summary is not metered.” Live: Copy did not spend a use at 10 or at 9 remaining, and was **blocked** by the cap dialog at 0 (no text was written to the clipboard).
- Auto-status claims do not match form Save (F2).

The worked example is independently correct. After importing the eight companies on a new project, the page showed 6 booked or paid, Fees agreed $5,900.00, Received $2,350.00, To collect $3,550.00; “Booth B2 is given to Blue Print Co and Zenith Print”; “No booth yet: Kite Media”; “$300.00 is held for cancelled exhibitors.” Copy summary:

```
My event: exhibitors
Enquiries: 1, booked: 5, paid: 1, cancelled: 1
Booth fees agreed: $5,900.00
Received: $2,350.00
Still to collect: $3,550.00
Held for cancelled exhibitors (check refunds): $300.00
No booth yet: Kite Media
Booth B2 given to: Blue Print Co, Zenith Print
```

That matches the published cards, warnings and “enquiries 1, booked 5, paid 1 and cancelled 1” line. Fabrikam’s enquiry and Orbit Labs’ cancellation are excluded from the four cards, as described.

The on-page FAQ is more careful: it does not call the tool Premium, and it says the tool “does not collect money or send invoices” and that the list “lives in your browser and is erased when you close the tab unless you save the project file.” There is no “enter things once” line on this standalone FAQ (that wording lives on Booth Manager).
