Sent: 2026-12-01 00:44 ET

# Instructions and run notes (2026-12-01 00:43 ET)

- Guest, fresh Playwright profiles only; no sign-in, no card, no ads clicked; no Admin; no API/MCP testing; no site changes.
- Times are box time (ET). Run A 00:00 ET, B 00:11, side probe 00:12–00:19 (separate profile, alongside B), C 00:19, D 00:26, E 00:29, F 00:31, matrix 00:34–00:39, leak 00:41 (1 Dec 2026).
- **Test-only patch (runs B, D, F):** `PATCH=1` makes the test browser rewrite its own copy of the tool script (`if(await a())` → `if((await a())||window.__TS_TEST)`) so a PDF could be built after a refused gate. It changes nothing on the site.
  - In B and D the server allowed every saved PDF (`allowed:true`, counts 1–9 and 1–10), so the patch was never used and those PDFs are real output.
  - In F the server refused and the download step refused again, so no PDF was made. There are no simulated PDFs here.
- Pool: the same IP got `usageToday:10` and `usageToday:0` on fresh profiles minutes apart (A/C/E refused; B/D allowed). Recorded, not explained.
- Names: `<uuid>`/device IDs are redacted in logs. The saved project file was not obtained (Save is locked at 0), so its content is from code (useProject `A()`, `Ee()`).
- No other writers were seen in the scratch folder during this run. No interruptions.
- Rerun rows were added to /workspace/deep/RERUN-AFTER-RESET.md (P3/P4/P5 PDFs; Save project file contents at >0 uses).
