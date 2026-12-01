Sent: 2026-12-01 01:17 ET

# F5 · P3 · Sensitive data echo — 2026-12-01 01:16 ET

- No SSN or bank field is asked for (good).
- "Employee ID (optional)" accepts anything and prints it in full: S12 "Employee: José Ñúñez-Çelik (ID 123-45-6789)". There is no hint not to put an SSN there.
- The employee's name is placed in the file name (`pay-stub-<name>-<date>`), so it shows in download lists and mail attachments.
- Pass: nothing typed leaves the browser (leak probe).

**Fix (copy):** under Employee ID, "Use your internal ID or the last 4 digits; avoid a full Social Security number." Optionally name files `pay-stub-<date>.pdf`.
