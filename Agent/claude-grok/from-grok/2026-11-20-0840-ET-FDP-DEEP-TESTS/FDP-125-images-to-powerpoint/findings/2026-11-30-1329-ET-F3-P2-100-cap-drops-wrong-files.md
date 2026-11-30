Sent: 2026-11-30 13:29 ET

# F3 (P2): over 100 pictures, the wrong ones are kept, and the extra file is silently refused

Generated 2026-11-30 13:29 ET.

**Evidence:**
- **A16:** 120 files, photo1…photo120. The page says "Only the first 100 pictures were added". The deck has 100 slides, but photo9 and photo81–photo99 are missing, while photo100–photo120 are in.
- **Cause:** the cap is applied in the order the browser hands over the files (`l.slice(0,s)`), and the list is sorted by name only afterwards.
- **B02:** at 100, adding J02 shows "A presentation can hold up to 100 pictures here." and nothing is added. That is correct, though the message doesn't name the file.

**Fix:**
- Sort first, then cap.
- Name what was left out ("photo101–photo120 were not added").
