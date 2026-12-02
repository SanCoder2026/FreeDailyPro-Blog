Sent: 2026-12-01 19:27 ET

# F6 — Flight numbers are sliced to 12 characters; typo PDF fonts are WinAnsi; Unicode official PDF unverified

The flight inputs use `maxLength={12}` and the writer does `slice(0,12)`. Official typo exports therefore stored `<script>aler` and `="=1+2" & qu`, not the full typed values. The CJK, emoji and Arabic characters typed in the same arrival-flight field never reached the PDF or CSV. The truncated `=…` value in the CSV was formula-escaped and quoted (`"'=""=1+2"" & qu"`). The script text is inert (not executed). Twelve characters covers a typical IATA flight number; longer codes are silently cut in the file a driver receives.

The typo official PDF is Letter, 1 page, pdf-lib, mark present, grouping and clock times independently correct. Fonts are Helvetica / Helvetica-Bold, Type 1 WinAnsi, not embedded. A Unicode guest name is therefore at risk in a handed-out PDF.

An uncharged project patch of Maya’s name to `Maya 李🎉رحلة <script>alert(1)</script>` with `plusOnes=2` reloaded into the board: the day heading read “Arriving (6)” / “Leaving (5)” (people, including plus-ones) while the top cards stayed 4 / 4 (guests), and the Unicode name rendered on the page. The official Unicode PDF/CSV were not captured (pool already at 0, R1).
