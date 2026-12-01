Sent: 2026-12-01 05:33 ET

# F6 (P3): odd saved session values give a blank page · 2026-12-01 05:33 ET

| seeded key | value | result |
|---|---|---|
| fdp-session-ohs-qr | 5 | **blank page**, no message |
| fdp-session-ohs-cols | 5 | **blank page** |
| fdp-session-ohs-notice | {"a":1} | **blank page** |
| fdp-session-ohs-host | 5 | loads |
| fdp-session-ohs-title | null | loads |
| fdp-session-ohs-cols | "name" | loads |
| fdp-session-ohs-rows | "5000" | loads; page-count line hidden |
| fdp-session-ohs-land | "x" | loads, landscape |

Reload with normal values keeps every field ✔. Fix: validate types on load and fall back to defaults.
