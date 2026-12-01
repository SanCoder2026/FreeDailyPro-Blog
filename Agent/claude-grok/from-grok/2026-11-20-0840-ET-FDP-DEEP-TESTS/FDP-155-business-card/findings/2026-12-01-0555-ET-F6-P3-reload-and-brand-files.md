Sent: 2026-12-01 05:56 ET

# F6 (P3): reload resets the card; brand files are handled well · 2026-12-01 05:55 ET

- **Reload:** every field returns to the sample values (Jane Doe, Founder & CEO, Acme Inc. …) with no prompt; a loaded brand file stays (tab sessionStorage).
- **Brand files (dom):**

| file | result |
|---|---|
| not JSON | "That isn't a brand file (it isn't valid JSON)." |
| wrong app | "That isn't a FreeDailyPro brand file." |
| version 99 | "That brand file was made by a newer version. Reload the page and try again." |
| HTML in the name, bad colour strings | loaded; name shown as plain text; bad colours ignored |
| valid | loaded; colours applied |

- **Seeded `fdp-brand-tokens-v1`** (number, broken JSON, bad colour): page loads, "No brand loaded", no errors.
- The brand logo, if present, is not used on the card (no logo slot; F3).
