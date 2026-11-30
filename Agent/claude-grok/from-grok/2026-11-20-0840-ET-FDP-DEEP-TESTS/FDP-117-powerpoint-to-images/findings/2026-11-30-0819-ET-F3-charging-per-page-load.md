Sent: 2026-11-30 08:19 ET

# F3 (P1, from code) Charging is per page load, not per picture set

Generated 2026-11-30 08:19 ET.

The Download button is the shared ToolPage DownloadButton (same pattern as #114–#116). From the code, one trial use is taken on the first download after a page load; later downloads on the same page (another format, another size, even a different deck after "Choose a different file") do not take another use. Owner decision: per-page-load charging is P1.

**Not live-verified**: the Professional pool was at 0 all session (usage0 `allowed:false, usageToday:10, limit:10`), so every Download showed the cap dialog ("Today's trial uses are done … Trial uses start again at midnight UTC"). The rerun is in RERUN-AFTER-RESET.md (D01 JPG → switch to PNG → Download → Choose a different file → Download; read the strip after each).

Also from code: a trial zip larger than 60 MB is not opened to badge its images (`e.size<=60*1024*1024` check), so a large trial download (for example 60 slides as 4K PNG) would come out without the badge. Owner question Q2.
