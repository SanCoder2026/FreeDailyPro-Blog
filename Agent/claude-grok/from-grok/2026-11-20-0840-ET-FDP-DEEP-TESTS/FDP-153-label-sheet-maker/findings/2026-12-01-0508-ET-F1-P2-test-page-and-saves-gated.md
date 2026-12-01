Sent: 2026-12-01 05:09 ET

# F1 (P2): the Test page is gated like a download, and Save project is locked at 0 2026-12-01 05:08 ET

Mode: real (guest, unpatched).

- The page says, in four places, to print the **Test page** on plain paper first (button note, How to use, Tips, FAQ).
- The Test page is an empty grid with numbers and no user data, yet it goes through the same download gate as the labels.
  - At 0 trial uses it opens the cap dialog ("Today's trial uses are done … downloading needs a pass"): `live/dom/cap-test.png`, `live/charge/charge.json` step "test".
  - In the code, "Make labels PDF" calls `logUsageNow()` and then the site download helper. "Test page" calls the helper alone, without the "already counted" (no-charge) flag. With uses left, it is therefore expected to cost a trial use (rerun row R1).
- The published video shows the button as **"Test page (free)"** (frame at 0:38, `video/frame-38s.png`). The live button is "Test page", so this is a change in behaviour.
- **Save project** at 0 uses also opens the cap dialog (reproduced from #151).
  - The project it saves is the shared event project (guests, pass key). The label text, copies, start position and custom grid are kept in component state, not in the project.
  - So Save project does not keep the labels (code; rerun row R3).
- **Charging per click:**
  - At 04:51 ET one fresh guest showed "10 remaining today" (pool flicker). A single Make labels PDF downloaded a real `labels-5160.pdf` (mark line ✔).
  - The network showed **one** `usage.log`, after which the server reported `usageToday: 10`, so the strip went 10 → 0.
  - The server count was already at the limit (shared pool), so this is the flicker, not proof of a double charge. The #151 double-count (tool log + helper log) is **not reproduced in the network log** here: one log call per Make labels PDF.

Fix:
- pass the download helper's no-charge flag for the Test page (it carries no user content), as the video shows;
- keep the label list in the project, or say plainly that Save project doesn't include the labels.
