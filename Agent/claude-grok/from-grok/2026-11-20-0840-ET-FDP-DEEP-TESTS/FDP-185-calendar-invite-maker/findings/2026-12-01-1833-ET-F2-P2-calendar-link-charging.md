Sent: 2026-12-01 18:34 ET

# F2 — P2 Calendar links call logUsageNow but do not increment usage

The Google Calendar, Outlook.com and Microsoft 365 buttons run `D`: validate, `if (!(await R())) return`, then `window.open`. `R` is `logUsageNow`.

Live, with usage JSON, 18:29–18:30 EST, remain 3 / `usageToday` 7:

- Google: remain 3→3, `usageToday` 7→7. Popup went to Google sign-in (stopped; no login). Template dates `20261215T140000/20261215T150000` + `ctz=America/New_York`.
- Outlook.com: remain 3→3, `usageToday` 7→7. Title "Outlook". `startdt=2026-12-15T19:00:00Z` / `enddt=2026-12-15T20:00:00Z` (14:00–15:00 EST).

An earlier Google click on the Team sync form also left the strip at 3→3 (dates `20261215T143000/20261215T160000` + `ctz` were correct).

If links are meant to be charged, this is a metering miss. If they are meant to be uncharged, the `logUsageNow` call is leftover and the copy "Nothing is sent from here" already matches live behaviour. See Questions.
