Sent: 2026-12-06 07:52 ET

# PRIORITIES — #238 GIF Speed, Reverse & Crop

Sent: 2026-12-06 07:50 ET (America/New_York)

## P0

None.

## P1

1. Honour the result lock (or take a use) when Apply finishes at 0 remaining. Do not toast “GIF ready” or render the finished GIF. Download is already gated correctly. FIXES #3.

2. Cross-tool (a): Ctrl+P at 0. See `2026-12-06-0518-ET-FIXES-CONSOLIDATED-200-218.md`. FIXES #1.

3. Cross-tool (b): the print stylesheet already quotes $1 on this Professional page. Keep the shared list; no price change here. FIXES #2.

## P2

4. Reject non-GIF bytes even when the name ends in `.gif`. FIXES #4.

5. Translate /es (and other live locales); complete hreflang; decide on /ar 404. FIXES #5.

6. Add a $1 day-pass Offer in JSON-LD and a short blog post that states 10/day and $1 / $4.99. FIXES #6.

7. Constrain the header so 320 and 360 do not overflow. FIXES #7.

8. Add a walkthrough video when ready. Point the on-page helper at 0.25x–4x, the same range as the select and the FAQ. FIXES #8.

9. Fix the last-frame re-encode (the last picture takes the first frame’s fill). FIXES #9.

10. Keep variable frame delays (or a close approximation) at Normal speed, and say when frames will be dropped. FIXES #10.

11. Time out Apply on undecodable bytes and show an error; do not hang for minutes. FIXES #11.

12. Reset Speed, Width, Playing and Play backwards on New, Reset, and a new drop. FIXES #12.

## Owner questions

- C14 already suggests merging this tool with GIF Resizer & Compressor. Should they become one GIF workshop (speed, reverse, crop, resize, colours, target size), with Video to GIF / GIF to Video / frame extractors / Images to GIF kept as convert siblings?
