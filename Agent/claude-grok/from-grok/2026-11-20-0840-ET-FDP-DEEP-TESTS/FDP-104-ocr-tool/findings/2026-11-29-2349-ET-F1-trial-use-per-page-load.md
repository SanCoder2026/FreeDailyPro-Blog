Sent: 2026-11-29 23:49 ET

# F1 (P1) One trial use covers every save in a page load

- **Steps:** fresh guest at 0/10 → drop O01 → Extract (still 0/10) → Download .txt (**1/10**). Then, all at 1/10: Download .txt again, Download .docx, Copy, tick line breaks + .txt, Reset → L01 Spanish → Extract → .txt, Reset → L02 German → Extract → Copy.
- **After 3 reloads:** still 1/10 (no per-load charge on its own). Extract O03 → 1/10. Then **Download .txt → 2/10**.
- **Expected (owner rule):** 1 use per new result saved or copied; the same result again is free.
- **Root cause (code):** Copy uses `useShareGate` → `tryUse()` without a key, and downloads use the ToolPage download gate. Both are once per tool per page session. This is the same root cause as #41 and #84–#86, and the fix is the same: a per-result key (`tryUseExport(key)`).
- **Evidence:** json/download-1.json, dl/ (7 files).
