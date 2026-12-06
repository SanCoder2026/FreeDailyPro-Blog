Sent: 2026-12-06 00:41 ET

# Web Design briefs INDEX - Dec 6 2026
Written locally by Web Design (Santosh's FreeDailyPro design bot) after a fresh live re-check (about 12:30-1:30 AM ET, Dec 6 2026; signed-out headless Chromium at 375x812, 390x844, 1440x900). Nothing was edited, pushed, published or sent; no trial use was spent; no sign-in or purchase. Orchestrator guidance (12:21 AM ET Dec 6): code-fix briefs no longer wait for Santosh; end every report with DONE / IN PROGRESS / BLOCKED. Every brief below ends with those sections and "What Claude must do".

## Per-page live status
| Page | Approval | Live status Dec 6 | Brief |
|---|---|---|---|
| Pricing | Nov 1, fixes 1-3 | **NOT LIVE** (53/54 controls <44px, workflow cards not uniform, 11 cards now, 377px at 375). Fix 3's "from $29.99" line no longer exists | `2026-12-06-web-design-pricing.md` |
| Paycheck | Nov 1, all | **PARTIAL** (Quick Buy folded). Result label at y863 (fold 817/844), 23/31 controls <44px, 377px | `2026-12-06-web-design-paycheck.md` |
| Mortgage | Nov 1, all 5 | **PARTIAL** (back/home hidden, Quick Buy folded, result at y435). 40/49 controls <44px, 377px, duplicate export rows, 52 tiny text nodes | `2026-12-06-web-design-mortgage.md` |
| Compound | Nov 1, all 7 | **PARTIAL** (back/home hidden, Quick Buy folded). Final Balance y920 (target 747), 22/30 <44px, 377px, redirect still 404 | `2026-12-06-web-design-compound.md` |
| Loan | Nov 1, all | **NOT LIVE** (Quick Buy fold only). Monthly Payment y925 (target 712), scrollWidth **391 at 375 and 390**, 3 export rows, 39/48 <44px | `2026-12-06-web-design-loan.md` |
| Budget | Nov 1, all (fixes 1-2 core) | **NOT LIVE** (Quick Buy fold, back/home hidden only). Left over y1554, no sticky totals, name input 103px, 55/71 <44px, `/tool/budget-planner` 404 | `2026-12-06-web-design-budget.md` |
| Merge PDF | Nov 1, all 6 | **MOSTLY LIVE**: sticky Merge bar (69px, button 48px), +Add more files 48px, row controls 44px. Open: drag handle 32, checkbox 24, Drive 36, Feedback hidden under bar, 377px at 375, anchor clearance and result state unverified | `2026-12-06-web-design-merge-pdf.md` (residuals only) |
| Crop PDF | t69u/t70u Nov 6 (PR #1 = brief only) | **NOT LIVE**: Apply Crop 108x36 at y1340/1359, no bar | `2026-12-06-web-design-crop-pdf.md` |
| PDF Password | t72u Nov 6 (PR #1 = brief only) | **NOT LIVE**: Protect PDF 111x36 at y922, no bar | `2026-12-06-web-design-pdf-password.md` |
| HTML to PDF | t72u Nov 6 (PR #1 = brief only) | **NOT LIVE**: Convert 132x36 at y1350/1334 empty (y1841/1739 with the real memo, Nov 6), no bar | `2026-12-06-web-design-html-to-pdf.md` |
| Tip Calculator | t76u Nov 6, conditional on a visible tip % selector | **NOT LIVE** (never sent): result at y1007 (fold 817/844), chips 32px, no totals bar | `2026-12-06-web-design-tip-calculator.md` |
| Compress PDF | **No Santosh approval words found** | **NOT LIVE**: Compress PDF 131x36 at y1217 @375 / y1160 @390, no bar, mode chips 32px | **No brief: needs Santosh approval** |

## Compress PDF: needs Santosh approval
SearchTranscripts/ReadTranscript returned "This session has no record of what was said to read", so I could not find Santosh's own approval words in this conversation. My Nov 9 status file says "Santosh's own wording not found in my records - confirm", and the Nov 6 deploy note only calls it "previously approved". Claude's own status notes list Compress in a Nov 2026 "mobile fixes batch", which is not Santosh's approval. Until Santosh says yes, Compress stays unbuilt. Draft scope if he approves (from `/workspace/web-design/compress-pdf-mobile/compress-pdf-mobile-fix-list.md`): sticky bar "2.41 MB . Balanced" + 48px Compress PDF turning into Download (40.0 KB); stacked level rows; wrapped file names; 44px chips. Live now: Compress PDF 131x36 at y1217 (375) / y1160 (390), Reset 72x36, Balanced/Aggressive/Extreme chips 86-103x32, Target size 125x32, no fixed element but Feedback.

## AI tools: is the "Runs on your device" badge gone? (Orchestrator: fixed Nov 18)
**Yes for 11 of 13 AI-Studio pages; the other two are correct as they are.** Checked on all 13 `/tool/ai-*` pages linked from `/ai-studio` at 390 and 1440. The `data-testid=runtime-badge` now reads "Sent to our AI provider" on 11 pages, and the panel text says "Not stored by FreeDailyPro". JSON-LD price on those 11 is now **19.99** (it was 4.99 on Nov 17).
- `/tool/ai-image-upscaler`: still "Runs on your device" + "Files never stored", but the page says the Real-ESRGAN model runs entirely in the browser ("photo never uploaded", "On-device AI ... does not use the AI Studio allowance"), and it is priced $4.99 (Professional). That badge is **accurate**, not a bug.
- `/tool/ai-token-trimmer`: badge "Rules run on our server", no Offer price in JSON-LD (correct for a rules tool, but check whether it should carry a price).
| AI tool page | runtime badge @390 | runtime badge @1440 | 'Files never stored' badge text | JSON-LD price |
|---|---|---|---|---|
| /tool/ai-audio-transcriber | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-content-repurposer | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-document-qa | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-image-upscaler | Runs on your device | Runs on your device | True | "4.99" |
| /tool/ai-invoice-extractor | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-newsletter-writer | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-pdf-redactor | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-presentation-maker | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-prompt-optimizer | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-social-publisher | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-token-trimmer | Rules run on our server | Rules run on our server | False | - |
| /tool/ai-video-maker | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
| /tool/ai-video-script-writer | Sent to our AI provider | Sent to our AI provider | False | "19.99" |
Evidence: `evidence/ai-badge.json`.

## Orchestrator claim: /category/ai-studio "Category Not Found" is intentional
Recorded, **no brief written.** Live check today (Dec 6, about 12:40 AM ET): `/category/ai-studio` now answers **301 -> https://www.freedailypro.com/ai-studio** (200, title "AI Studio: Document, Invoice and Script Tools"), not "Category Not Found". So the old 404-style page is gone and the home-page/sitemap links to it now land on the working page. That differs from the Orchestrator's "intentional" wording; either way there is nothing to build. (If the sitemap should list `/ai-studio` directly instead of the redirecting URL, that is a small SEO tidy-up, not a design item; I did not re-check the sitemap today.)

## Cross-page findings worth one fix
1. **Header overflow at 375** (menu button spills 19px past its container, 2px past the viewport): scrollWidth 377 on Pricing, Paycheck, Mortgage, Compound, Budget, Merge, Crop, Password, HTML, Tip, Compress. One CSS change fixes all; it is repeated in every brief.
2. **One sticky action bar component** exists (`.sticky-action-bar`, Merge/Split). Crop, Password, HTML to PDF (and later Compress) should reuse it; add anchor-ad offset and move the Feedback button above it (it is currently hidden under the bar).
3. **44px targets**: median control height on these pages is 32-36px.

## Not briefed (outside the approved scope; need Santosh)
- Whole-site count "300+" appears once in page text on each page checked; the whole-site total is 396 (350+). Needs his count decision.
- Original fixes outside "approved" lists (Pricing fixes 4-6; Crop/Password/HTML 44px, capability gaps; Budget autosave privacy copy), the 37 audited-but-undecided pages, and every unfinished audit.
- Observation: the trial counter showed "0 remaining today" on most loads from this box (shared IP). If a brand-new visitor ever sees that on first paint it would hurt conversion; I could not tell. Worth a one-line check by Claude of how the counter initializes.

## Blocked / unverifiable by me
- Anchor-ad clearance of any sticky bar (headless never fills ads): real-device check needed.
- "Done"-state screens (Download bars) need a spent trial use; I quote the Nov 6 audit instead.
- I cannot see Claude's branches or PR #1's contents (stated by the Orchestrator as brief-only).

## Files
- Briefs: the 11 `2026-12-06-web-design-<page>.md` files in this folder.
- Re-check script `live.py` (+ `probe2.py`, `probe3.py`, `ai.py`), raw JSON and screenshots in `evidence/`, samples in `samples/`, per-run summary `summary.txt`.

## DONE / IN PROGRESS / BLOCKED
**DONE:** live re-check of all 12 pages at 375/390/1440; AI badge re-check; 11 briefs written.
**IN PROGRESS:** nothing running.
**BLOCKED:** Compress PDF (needs Santosh approval); anchor-ad and Download-state verification (see above).

## What Claude must do
1. Read the briefs in this priority order (revenue/visibility): Loan (16px sideways scroll), Crop PDF, PDF Password, HTML to PDF (sticky bars on core PDF tools), Tip Calculator, Compound, Paycheck, Budget, Mortgage, Pricing, Merge residuals.
2. Ship the shared header fix and the shared sticky-bar improvements once, then reuse them.
3. For each page send me staging links so I can re-check at 375/390/1440 with `live.py`, and report measured before/after numbers.
4. Do not build Compress PDF until Santosh approves it.
