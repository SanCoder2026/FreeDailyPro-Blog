Sent: 2026-12-01 05:33 ET

# FDP-152 HR Desk (hr-desk): report addendum v2

Generated 2026-12-01 05:09 ET. **This addendum supersedes nothing.** The sent FDP-152 package (`FDP-152-hr-desk-2026-12-01.zip`) stays as delivered. This file only adds the per-check table for all 22 checks that the original REPORT.md left out. Each row is built only from findings already in that zip (REPORT.md, findings/F1–F9, Q-owner-questions.md, SIGNIN-NEEDED.md). Nothing was re-tested.

Result key:
- **PASS / FAIL / PARTIAL / N/A** as in the other reports.
- **UNVERIFIED-GATED** = the check needs the HR Desk plan or trial. The guest stopped at sign-in, and the only evidence is sim-module or code. The matching SIGNIN-NEEDED.md row number is given.

## The 22 checks
| # | check | result | evidence / severity (from the #152 zip) |
|---|---|---|---|
| 1 | Capability | UNVERIFIED-GATED | Desk UI gated (SIGNIN 3–8). Sim-module: roster → offer letter, pay stub, timesheet, certificate, welcome, checklist, packet ZIP and CSVs all build. P2 maths issues in F1 |
| 2 | Completeness vs competitors | PARTIAL | not in this build: leave/PTO, tenure, prorating, reviews; End date unused (REPORT scope, F1, F5, Q5). Judged from code + the page's own list |
| 3 | Ease of use | UNVERIFIED-GATED | live UI not reachable (SIGNIN 3, 13). Code: no confirm on "Remove this person" (F5); silent CSV import changes (F2) |
| 4 | Layout attractiveness | PARTIAL | guest paywall page clean; overflow 329/320 and 377/360 (F7). PDFs: signature-row overlap, cut label (F4) |
| 5 | Payment process | PASS | "Start 7-day trial" → sign-in page (`/profile?returnTo=…autoBuy=workflow:hr-desk`); stopped there (REPORT, test case G2). Stripe step gated (SIGNIN 2) |
| 6 | Information correct | PARTIAL | preview file names ≠ real names (F6); I-9 "3 business days" computed as calendar days (F3); guide-post claims vs F5 (F7) |
| 7 | Indexing | PASS | 200, canonical, hreflang (F7) |
| 8 | SEO | PARTIAL | title, description, canonical, FAQ, JSON-LD ✔; locale pages in English; /ar 404 (F7, F8) |
| 9 | Blog post | PARTIAL | guide post exists and is accurate on price and not-legal-advice; two claims to align (F7) |
| 10 | YouTube video | FAIL | no HR Desk video; the page links only the channel (F7, Q6) |
| 11 | FAQ and guide | PARTIAL | 5 FAQ items, candid; "Remove a person when they leave" tip conflicts with F5 |
| 12 | Video matches | N/A | no video (F7) |
| 13 | Storage | UNVERIFIED-GATED | code + sim: memory only, project file, beforeunload, nothing in storage (REPORT, SIGNIN 11) |
| 14 | Sharing | PASS | "Share this tool" and "Create Shortcut" on the guest page (evidence/results/side/side.json pageText); the Desk promises no sharing feature |
| 15 | Downloads | UNVERIFIED-GATED | every file sim-module; no real Desk download possible as a guest (SIGNIN 8) |
| 16 | Usage count | UNVERIFIED-GATED | Desk files use the no-charge download flag (code); mark/ads for subscribers unknown (SIGNIN 9–10, Q1) |
| 17 | Category placement | PASS | Business & Documents, Workflow Products |
| 18 | Site section | PASS | listed on /workflow-products and /pricing at $29.99 (F8) |
| 19 | AI need/demand | PASS | real need for small US employers; no AI needed (F9) |
| 20 | Merge better? | PASS | keep; let the roster open the Premium single tools pre-filled (F9) |
| 21 | Remove? | PASS | no |
| 22 | Duplicates | PARTIAL | lighter copies of the offer-letter, pay-stub and timesheet tools; same framework as Freelancer and Landlord Desks; keep separate (F9) |

## P0 / P1 status (unchanged from the sent report)
- **P0:** none found. Sim run: 0 hits in 106 requests; the code has no network or storage calls. A live typed-data run needs the plan (SIGNIN 1).
- **P1:** none.
