Sent: 2026-11-30 02:20 ET

# F2 (P1) One trial use covers every save in a page load

- Fresh guest at 0/10 → drop J01-full.jpg (0/10) → Remove hidden data → **1/10**, file saved.
- Then, all at 1/10 without reloading: Remove again (same file, re-save); untick rotation + Remove; **Clear → drop P01-full.png → Remove** (new result, PNG saved); **add W01 + J15 → Remove** (new 3-file ZIP).
- Reload ×3 → still 1/10 → drop J14 → Remove → **2/10**.
- At 10/10 on the page that charged the 10th use: drop J01 → Remove → a new 2-file ZIP downloads, counter stays 10/10 (Z01). A new page at 10/10 shows the cap dialog (correct).
- **Expected (owner rule):** 1 use per new result saved; per-page-load charging is P1.
- **Cause (inferred from behaviour):** the shared `logUsageNow()` usage hook logs once per page load (same pattern as #103–#106).
- Evidence: json/download.json, results/out/D0*, Z01.
