Sent: 2026-12-01 04:42 ET

# F9: data flow, "wow" for a paying owner, duplication and keep/merge 2026-12-01 04:42 ET

**What $29.99/month buys today** (code + sim-module):
- a roster (typed, CSV or JSON);
- one-click simplified offer letter, weekly timesheet, pay stub with YTD, certificate and welcome letter;
- a 4-PDF onboarding packet ZIP with an SHA-256 manifest;
- a 10-item onboarding checklist with due dates;
- issued-documents and activity CSVs;
- a project file.

**Against the separate tools:**
- **Offer letter:** Employment Offer Letter (Premium) has templates, internship/full-time variants and Word output. The Desk's letter is one fixed template (PDF only).
- **Pay stub:** Pay Stub Generator (#145, Premium) has employee ID and richer layout. The Desk's stub is simpler but adds YTD from the log, which the single tool can't.
- **Timesheet:** Timesheet Generator (#144) has weekly/fortnightly/monthly. The Desk has weekly only.
- **Experience letter, handbook:** link out only.

The Desk does **not** hand the roster to any of them. A subscriber who wants the better single-tool output retypes everything, and pays Premium on top (premium:false).

**Wow:** the strongest moments are the packet ZIP with a manifest, the checklist with I-9/W-4 dates, and YTD from issued stubs. The weakest is that "fills the offer letter, pay stub, timesheet" means the Desk's own lighter copies, not the tools the page links to.

**Duplication:**
- **Freelancer Desk (#149) and Landlord Desk** share the framework (project file, packet ZIP, log CSV, profile bar) but have different records: clients/ledger, tenants/rent, employees/onboarding. **Keep separate.** Fix shared bugs once in the shared modules (UTC today, money parser, PDF font, negative text in CSV).
- **C34 tools:**
  - Job Post / Multiple Job Posts are pre-hire. Keep. Add "Add hire to HR Desk".
  - Employee Handbook / HR Policy Pack: keep. Linked ✔.
  - Cover Letter Maker and Resume Builder are for job seekers, not employers. No overlap.
- **Merge candidates inside the Desk:** none. Instead, let the roster **open** the single Premium tools pre-filled (offer letter, pay stub, experience letter) and count them under the Desk plan. That removes the duplicate lighter templates over time.

**Not present, but expected by a small HR buyer** (code; not claimed as broken): leave/PTO balances, end-of-employment steps (End date unused, F5), reviews.
