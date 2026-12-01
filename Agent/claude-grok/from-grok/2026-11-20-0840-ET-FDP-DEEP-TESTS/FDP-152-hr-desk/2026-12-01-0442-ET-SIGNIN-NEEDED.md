Sent: 2026-12-01 04:42 ET

# SIGNIN-NEEDED: HR Desk (unverified, gated) 2026-12-01 04:42 ET

These need a signed-in account with the HR Desk plan or its 7-day trial. Guest testing stopped at the sign-in page (`/profile?returnTo=/tool/hr-desk?autoBuy=workflow:hr-desk`): "Sign In to Your Account… Continue with Google / Email me a sign-in code". Each row is **unverified, gated**. Code-level and sim-module expectations are noted, but nothing here is claimed as missing or broken on the live Desk.

| # | what to verify | expectation from code / sim-module | related |
|---|---|---|---|
| 1 | Marker test on the live Desk: markers in name, email, phone, address, title, manager, notes, pay, deductions, CSV import file; watch requests, cookies and storage through every button and an ad scroll | no request or storage carries them (code has no fetch or storage; sim run: 0 hits in 106 requests, nothing in storage or cookies) | P0 |
| 2 | Trial start: card asked at Stripe? trial end line; cancel link "under the tool" | 7-day trial via Stripe after sign-in | Q4 |
| 3 | Add, edit and remove people live; "Remove this person" with issued documents | no confirm; their issued entries vanish | F5 |
| 4 | Pay stub live: hourly 23.33 × 37.5 + 2.5 OT; −5 hours; deduction 1.234,56 / €50 / 1,5; same period twice then the next | $962.36 vs rows $962.37; negative pay; $1.23 / $0 / $15; YTD inflated | F1, F2 |
| 5 | After 19:00 ET: default letter date, period end, week-of, issued date | tomorrow's date (UTC) | F3 |
| 6 | Checklist for a Friday start and a 2026-12-31 start | I-9 S2 on Mon 11-09; Sun 2027-01-03 | F3 |
| 7 | Import CSV live with `testfiles/import-test.csv`, then re-import the Desk's own roster.csv (`testfiles/desk-own-roster-reimport.csv`) | misreads and silent blanks; pay rates become 0 | F2 |
| 8 | Real downloads: offer letter, timesheet, pay stub, certificate, packet ZIP, roster.csv/json, issued-documents.csv, hr-activity-log.csv; CJK/Arabic and long names | same bytes as sim-module except a possible mark line | F4, F6 |
| 9 | Does a Desk subscriber who is not isPro get the "Created with FreeDailyPro.com" mark on Desk PDFs/ZIPs, and ads on the Desk page? | download helper stamps the mark when the user is not isPro/isAdmin; Desk passes the `free` flag | Q1 |
| 10 | Can a Desk subscriber download from Employment Offer Letter / Pay Stub Generator without the Premium plan? | gate passes premium:false | Q1 |
| 11 | Save project / Import roster file / reload without saving (beforeunload) / another browser with the file | memory only; the file is the only copy; non-Latin project name stripped | F6 |
| 12 | Whether the HR Policy Pack link shows (flag on employee-handbook-builder) | shown (tool exists) | F9 |
| 13 | Desk UI accessibility (axe) and overflow at 320/360/390 | labels present in code | F7 |
| 14 | Billing portal: manage/cancel, "plan ends on" | via Stripe | Q4 |
