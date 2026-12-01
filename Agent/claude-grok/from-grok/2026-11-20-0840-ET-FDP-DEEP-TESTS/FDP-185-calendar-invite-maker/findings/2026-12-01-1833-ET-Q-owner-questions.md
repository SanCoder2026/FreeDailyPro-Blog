Sent: 2026-12-01 18:34 ET

# Questions

1. **Calendar links and trial uses.** Code on the Google / Outlook.com / Microsoft 365 buttons calls `logUsageNow`, but live `usageToday` and the remaining-today strip did not change (F2). Should a calendar link spend a use, the same as an `.ics` download, or stay uncharged as "Nothing is sent from here" already implies? Please pick one rule so the helper and the copy can match.

2. **Per-IP cap versus deviceId (QA442).** Every new Playwright guest context on this run opened at 10 remaining with a new `dev:` scope in `fdp-usage-v1`, even after another context on the same box had spent uses. The stated per-IP cap of 10 was not observed across those contexts. Is that expected for automated clients, or should the cap also bind a shared IP?

3. **Cap modal copy on a non-PDF tool.** This run did not photograph the cap dialog at a usage-JSON 0 (R1). When it is shown, should the sentence mention a PDF/image mark even though this tool only writes `.ics` and a project JSON?

4. **Ctrl+P mark (F4).** Same standing question as earlier tools: should a browser print of the workspace carry a mark, including at 0 remaining?
