Sent: 2026-12-05 23:29 ET

# F2 — P2 Completeness and Event project join-up

**Severity:** P2

This page is a two-mode Professional tool: **Capture leads** (a phone list) and **Print sheets** (blank landscape PDFs). It does that job cleanly. Gaps that matter on a show floor:

- There is **no Try a sample**, **no project bar**, **no Save / Open project**, and **no CSV import** on the standalone URL (live-verified in the button list and storage keys). Leads live only in `sessionStorage` key `fdp-visitor-leads-v1`. `fdp-project-v1` stayed `null`. A second tab in the same browser context opened at 0 leads while the first tab still held 5. Reload of the same tab kept all 8 official leads.
- The hero says “Part of Event Suite · used in Event Booth Manager.” The official blog says the workspace adds a shared project and that “the workspace does not rewrite one tool from another.” On this URL, exhibitors from #195 / #183 and guests from #177 are not read or written. `leadOps-D1HdMDUH.js` is byte-identical to the module shipped with Booth Manager #183, so the Premium pack can still embed the same list logic, but the Professional page does not join that project.
- There is **no consent checkbox or CSV column**. The FAQ correctly tells the exhibitor to collect details only with the visitor’s agreement; it does not claim a consent log. Flagged as an owner question, not a legal finding.
- Live-verified absences (not claimed on the page): badge scan, QR check-in, CRM column names (HubSpot / Salesforce), lead scoring beyond hot / warm / cold, a hosted lead link, and a filled-in (non-blank) PDF of captured rows. Copy email addresses and per-lead Thank-you text are present and work.

None of these lost or mangled a captured lead in this run. They do leave a gap against the “shared Event project” story and against a full booth lead app.
