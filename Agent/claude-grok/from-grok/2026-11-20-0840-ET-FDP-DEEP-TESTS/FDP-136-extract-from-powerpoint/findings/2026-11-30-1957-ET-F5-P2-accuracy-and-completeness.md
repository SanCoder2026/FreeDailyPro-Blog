Sent: 2026-11-30 19:57 ET

# F5 (P2): visible text lost, escapes, tables in .txt, media and embedded files ignored

1. **Text inside mc:AlternateContent is skipped:** slide 5's box `ALTCONTENT-VISIBLE-136` (PowerPoint wraps newer shapes such as some text boxes, ink and 3-D models this way) is missing from every output. The slide is shown as "Untitled slide first line" with no body. Fix: walk mc:Choice (or mc:Fallback) like a group.
2. **_xHHHH_ escapes** are written literally (`A_x000B_B_x0007_C`). Decode them, turning _x000B_ into a line break and dropping the other C0 characters.
3. **Tables in .txt** are tab-separated rows with cells like `=HYPERLINK("http://evil.example","x")`, `+SUM(1,2)`, `@cmd`, `=cmd|' /C calc'!A0` kept raw. A .txt is not a spreadsheet, but Excel's text import evaluates "=" cells. There is no CSV option (completeness: a "Tables to CSV/Excel" choice would help, with the same ' prefix #135 uses). Rerun row: open the .txt in desktop Excel.
4. **Video/audio and embedded files** (ppt/media/media1.mp4, ppt/embeddings/oleObject1.bin) are neither extracted nor mentioned. Competitors extract media. Suggest "Media" as a 4th choice, or at least a count ("1 video and 1 embedded file are not included").
5. **Comments** are not extracted. This is safe (no author names leak) but a gap for review workflows. Optional, with authors shown only after a tick.
6. **Order** follows the shape order in the file (documented on the page). Charts are counted as "(1 chart or diagram not included)" (good; Extract Charts #135 could be linked there).
