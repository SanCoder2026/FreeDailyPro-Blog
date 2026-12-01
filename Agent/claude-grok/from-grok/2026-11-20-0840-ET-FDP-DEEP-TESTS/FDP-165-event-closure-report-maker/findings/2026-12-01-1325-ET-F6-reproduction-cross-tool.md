Sent: 2026-12-01 13:26 ET

# F6 · Cross-tool findings, this tool · 2026-12-01 13:25 ET

| finding | result |
|---|---|
| European-format / odd numbers in **this page's boxes** | **N/A** — there are no numeric boxes. Venue, organiser and notes are text. |
| Odd numbers in an **opened project** | **Reproduced (P3):** plus-ones `"1e9"` became 19; several junk expenses/sessions were refused with a toast, no crash. |
| Date misreads, event end before start, UTC “today” after 7 pm ET | **Not reproduced** / **N/A** on this page (no date box). Programme days are labelled from `YYYY-MM-DD` at UTC noon, so the calendar day does not shift. |
| Unvalidated / negative amounts | **N/A** on this page. A negative amount already in a project is summed as-is in `statementOps` (sim: −50 cost → profit $50). Invalid amounts on Open are dropped. |
| Currency symbols other than $ treated as dollars | **Not reproduced** here — other-currency lines are skipped and counted (“1 entry in other currencies not counted (EUR costs 200.00)”). |
| Non-Latin text as images or dropped | **Reproduced (P3):** CJK and emoji are drawn as images in the PDF; visually present, not in the text layer. Preview keeps the characters. File name is always `event-closure-report.pdf`. |
| Long text / many items | **Not a bug:** long bullets wrap; 80 tasks paginate; open tasks in the report are capped at ten plus “and N more.” |
| Word `nodebuffer` | **N/A** (no Word). The generic font note wrongly mentions a Word file (F3). |
| Form lost on reload / crash on odd data | **Partial:** project data kept; report notes lost (F1). Odd file did not crash (F4). |
| Cap dialog sentence | **Reproduced**, and it is appropriate here (this tool has a PDF). |
| Trial mark / exemption | Tool id has no `sign` (and no other exemption word). A trial PDF should be stamped. Sign-off is not a section on this report. Real stamp **UNVERIFIED-GATED**. No mark notice on the page (F2). |
| Badge covering footer / page number | **Unverified** until a real stamped PDF (R7). Sim footer is centred; short names likely clear the badge, long names may not. |
| Limit bypass via Ctrl+P or preview | **Reproduced:** preview is live and uncharged; Ctrl+P at 0 prints the full preview (3 pages). |
| “My event” bar / pass-key warning | **Reproduced / works:** warning shown; Sample offsite carried into Event Budget Planner, Checklist, Agenda Builder and Profit Ledger in the same tab. This report **does** pull budget, checklist and programme data from that project, and the figures matched independent maths. Save project is locked at 0. |
| Sample buttons | **Works:** “Try a sample” loads Sample offsite (8 guests, 6 sessions, $5,000 / $2,121.70, 1 of 3 tasks, ClearView AV accepted quote). |
| Mobile overflow, /ar 404, English locales | **Reproduced** (F5). |
| Per-file / per-format / per-click charging | **UNVERIFIED-GATED** with uses. At 0, Copy, PDF and Save are all locked. Code: PDF uses unkeyed `logUsageNow` then the download helper (possible second gate); Copy uses `gateShare`. Rerun R2–R6. |
| Double counting, Test/preview charged | Preview not charged. Double-count of one PDF click needs the rerun. |
| Header/footer collisions | No PDF header. Footer vs badge: see above. |
| Wrong blog / FAQ sentences | **Reproduced:** “Copy text is not metered”; Save-the-project wording; “counts only.” Worked example figures are exact. |

No P0 privacy leak.
