Sent: 2026-12-01 18:45 ET

# Rerun after reset — FDP-186 Event Landing Page Generator

| ID | Why | What to do |
|---|---|---|
| R1 | Opening remain / usage jump | Already noted (first open 0; hunts 10; one click 9→0 / `usageToday` 1→10). Do not spend extra uses to map the IP vs deviceId cap unless the owner asks. |
| R2 | #185-style rapid re-download skip | Not run here because the charge session jumped to 0 before the rapid loop, and the follow context opened at 0. From a guest at 10, click Download 8–12 times on the same page with `fdp-usage-v1` logged every time. |
| R3 | Copy HTML metering | Official blog: not metered. Standing policy: copy counts. Live at 0 was mixed. From a guest with uses, click Copy and record remain + `usageToday`. Then repeat at 0. |
| R4 | Save project with uses | Save was only tried at 0 (no file, cap shown). From a guest with uses, confirm Save charges one use. |
| R5 | axe and WebKit/Firefox matrix | Not run on this pass. |
| R6 | Generated-page responsive/print | Official HTML can be opened at 320/360/768/1280 and printed; this run checked the markup and the tool-page overflow only. |

Official sample HTML, ICS instants, XSS escaping (preview + official), dark-yellow theme, link allow-list, cap dialog wording, `/ar` 404 and Ctrl+P at 0 do not need a rerun unless the product changes.
