Sent: 2026-12-01 13:26 ET

# F1 · P2 · Completeness (no survey/NPS/sign-off), notes not stored in the project, tax not labelled · 2026-12-01 13:25 ET

**What the tool is (learned from the live page and code, not the brief):** Event Closure Report Maker builds a post-event report from the shared Event project. Inputs on this page are report title, venue, organiser, six section ticks (Overview, Attendance, Programme, Finance, Tasks, Vendors), four note boxes (Highlights, What went wrong, Lessons and recommendations, Thanks) and a heading colour. Attendance, programme, finance, tasks and vendors are pulled from the project (guest list, sessions, expenses and budgets, tasks, vendors and accepted quotes). Outputs: an on-page preview, Copy text, and Download PDF (`event-closure-report.pdf`). There is no Excel, CSV, Word, .ics or print layout. There are no numeric boxes on this page.

**Completeness vs a typical wrap-up report:**
- Present: overview, attendance counts and a rate, programme day counts, income/costs vs budget, profit and margin, per-head figures, open tasks (first ten) and owners, accepted vendor quotes, lessons and thanks.
- Missing: survey / NPS, sponsor deliverables or ROI, schedule adherence, vendor ratings, an action-item list with due dates, an appendix, a sign-off block, and CSV. Programme is a session count per day, not the schedule itself. Finance does not print the tax total even though costs are gross of line tax (see below).

**Notes are not in the project.** Title, venue, organiser, the four note boxes, the colour and the section ticks are React state only. After a reload the Sample offsite *project* was still there (dates, $2,121.70 costs, tasks), but venue, organiser, highlights and the custom title were empty again (`live/dom/dom.json` afterReload). The blog says "Save the project so the report can be rebuilt after a late invoice." Saving the project would keep guests and expenses, not the words that make the report a report (Q3).

**Tax is applied and not labelled.** Sample expenses are $1,200 and $760 with `taxType: sales_tax`, 8.25%, `taxIncluded: false`. The report shows Costs **$2,121.70**, biggest costs Venue **$1,299.00** and Audio visual **$822.70**, with no mention of the $161.70 tax. Independent maths and `budgetOps` `f` match those figures. A `taxIncluded: true` $1,000 receipt stayed $1,000, even when `project.finance` said tax was not included — the #163 overwrite is **not reproduced** here (the report uses each expense's own flags). The figure is consistent with the data model; a printed report that never says tax was added is still easy to misread (Q4).

**Attendance 0% is written as "has not been marked yet."** The FAQ and blog describe this, and the rate formula (attended ÷ (attended + confirmed)) is documented and exact: 2 of 3 = 67% on the rich project. Invited, declined and waitlist are not in the rate; plus-ones are only in "people to feed."

Evidence: `live/dom/dom.json`, `live/sim/sim.json`, `analysis/independent-check.json`, `now/js/EventClosureReportMaker.pretty.js`.
