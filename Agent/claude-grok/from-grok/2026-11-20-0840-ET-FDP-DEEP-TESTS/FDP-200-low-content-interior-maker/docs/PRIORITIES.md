Sent: 2026-12-06 01:03 ET

# Priorities — FDP-200 Low-Content Book Interior Maker

P0 first, then P1. Owner and policy items are questions, not orders.

## P0

None. No content left the tab in the captured POSTs. No XSS from the owner-page title.

## P1

1. **Blank interiors do not build, and the failed Make still spends a use (F1).** pdf-lib throws `Can't embed page with missing Contents` because blank proto pages have no content stream. Remain 10→9, no PDF. Fix the empty-page embed (or add pages without `embedPdf`), and do not keep the use if the file was not built. Replace the “fewer pages or wider spacing” toast.
2. **Trim-specific KDP maxima are missing (F2).** Official `official-lined-8.5x11-828p.pdf` is 828 pages at 8.5×11 in. KDP black ink / white paper max for 8.5×11 and 8.5×8.5 is 590 pages ([Set Trim Size, Bleed, and Margins](https://kdp.amazon.com/en_US/help/topic/GVBQ3CMEQW3W2VL6), read 6 December 2026). Warn or block before Make. 8.25×6 / 8.25×8.25 stop at 800.
3. **Trial badge is inside the 0.25 in KDP unsafe zone and in the verso gutter (F3).** Bottom-right pill starts about 0.14 in from the trim. Writing lines are clear of it; a trial upload can still fail margin review. Keep every edge of the badge ≥ 0.25 in from the trim and out of the verso gutter, or say the trial PDF is a preview and that a pass removes the mark. Paid removal was not tested.

## P2

4. Official blog omits 10 uses/day, $1 and $4.99 (F4).
5. Hero “Ads-free unlimited usage” / “Ad-free unlimited use,” no Professional chip; `/ar` 404; English H1 on locale pages; 9 px overflow at 320 and 17 px at 360 (F5).
6. Hidden owner-page title leaks into later PDF Title fields; mixed Arabic + Latin title renders `=1+2` as `2+1=` (F6).
7. Tip points at a “cover template” in the Spine calculator; Book Cover Maker is not linked (F7).

## P3

8. Missing some KDP trims; no page numbers/headers (already disclosed as repeating pages only); Creator still `pdf-lib`; unembedded Helvetica; JSON-LD lists $4.99/month only; ink accepts `7.5` as a percent; no on-page YouTube walkthrough (F8).

## Questions

- Should a failed Blank Make refund or never take the use?
- Should counts under 24, or above a trim’s KDP maximum, be blocked, or only warned?
- Please confirm a paid download has no badge.
