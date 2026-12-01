Sent: 2026-12-01 01:17 ET

# F3 · P2 · Profile and persistence don't match the page — 2026-12-01 01:16 ET

- **Form lost on reload.** Employer, employee and rate typed, then reloaded → all empty (side.json `afterReload`). The page says the business profile is "Kept in this tab only"; the profile is, but the stub form is not.
- **Profile can only be loaded here.** Save profile is disabled until a profile is loaded (the side probe click timed out on a disabled button), and there is no profile editor on this page.
- **Profile fields ignored:** a crafted v1 profile (name, address, taxId 12-3456789, email, PNG logo, defaults.currency EUR, defaults.paper a4) filled only the employer name and address. The rate label stays "($)", the PDF stays Letter, and the logo and tax ID appear nowhere.
- **Clear** asks "Clear the profile from this tab? Save it first if you want to keep it." Afterwards the bar says "none loaded", but the employer and address stay in the form.
- Pass: the profile is held in sessionStorage `fdp-business-profile-v1` only (tab-scoped); nothing in localStorage or IndexedDB.

**Fix:** keep the form in the tab session too, or state "this form is not kept"; allow creating a profile from the employer fields; use or hide the profile's currency, paper and logo; clear profile-filled fields on Clear.
