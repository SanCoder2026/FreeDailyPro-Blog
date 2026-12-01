Sent: 2026-12-01 18:45 ET

# F6 — P2 Join-up and empty social description

Title and When are pre-filled from the Event project. Venue, address, tagline, about, RSVP, button text and organiser live in component state and are cleared on reload. After a reload, title and When snap back to "Sample offsite" and "November 13, 2026 to November 14, 2026"; Sample offsite remains in the tab.

Official `sample__index.html` (no extra typing) has `content=""` for both the meta description and `og:description`, no Where section, and an empty footer. The official guide says tagline (or the first 160 characters of About) is the description — when both are blank, the title is not used as a fallback.

The in-page how-to tells the guest to add a tagline, venue and address themselves, so this is partly disclosed. It is still easy to publish a sample-based page with a blank description.
