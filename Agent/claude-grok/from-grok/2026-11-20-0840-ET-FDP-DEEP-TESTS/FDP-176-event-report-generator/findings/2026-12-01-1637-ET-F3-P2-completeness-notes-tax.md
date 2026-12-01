Sent: 2026-12-01 16:38 ET

# F3 — P2: completeness, notes lost on reload, tax unlabeled

## What Premium adds

The ConnectedApp is the wrap-up pack: #167 statement, dietary/access summary, #165 closure report, and certificates. The closure report step is the same JS as #165. It still has no survey / NPS, sponsor ROI, sign-off, appendix, or action items with due dates.

## Notes are not in the project

Venue “Harbour Hotel test venue”, organiser “Maya Patel organiser” and highlights “Great turnout and clear AV.” appeared in the on-page preview (`before.preview: true`). After reload, those three fields were **empty**. The Sample offsite project remained, including finance ($5,000 / $2,121.70). This reproduces #165. Save would keep guests and expenses, not the words that make the report a report.

## Tax

Independent maths: Venue $1,200 + 8.25% = $1,299.00; AV $760 + 8.25% = $822.70; total costs **$2,121.70**; profit **$2,878.30** (57.6%); under budget $2,478.30; per head at 5 people $424.34 / $1,000.00. Official closure PDF, Copy, and profit PDF all match.

The profit PDF labels “Tax paid on costs: $161.70 (tax collected on income: $0.00). Information only, not tax advice.” The closure PDF prints the gross biggest-cost lines and does not mention tax.

Attendance: attended 0, 5 confirmed not marked, “Attendance has not been marked yet.” No fake 0% rate and no Infinity/NaN. People to feed: 5. Rate formula (`attended / (attended + confirmed) * 100`, same as #165) is `null` when attended is 0 or expected is 0, which is why the unmarked sample uses that sentence. Margin is `null` when income is 0; break-even is `null` when ticket price is not `> 0`; per-head is hidden when Heads is `0` (see F1). Live Heads `0` and Ticket price `0` confirmed the hidden lines.

There is no thank-you-letter step. “Thanks” is one of the four closure note boxes, and those notes are not in the project (lost on reload). Certificate types include appreciation; that is a certificate, not a letter.

Vendors on file: 3; only “ClearView AV: Projector, mics, 2 days, $760.00” is listed.

Dietary official PDF: 5 to feed; vegan, vegetarian, halal, nut allergy; Amara Okafor (table 2): step-free access.

Suggested direction: store venue, organiser and notes in the project. Label tax on the closure PDF. List every vendor or explain the filter. Do not use the word “free” in new copy.
