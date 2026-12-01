Sent: 2026-12-01 17:53 ET

# F6 — Cross-tool findings (reproduced / not / N-A)

| Finding | Result |
|---|---|
| Number and date misreads in any visible input | **N/A** on the guest landing (no inputs). In-app tax rate is UNVERIFIED-GATED (R3). |
| My event project bar and guest-pass key warning | **N/A** on the guest landing (no Project bar). Shipped on the gated workspace (R2). |
| Cap and paywall wording, mark, Ctrl+P bypass | **Partial.** No use-cap dialog (Workflow has no trial uses). Paywall is sign-in then Stripe (stopped at sign-in). Ctrl+P 3 Letter pages, no mark, includes the marketing page. Official output mark UNVERIFIED-GATED. |
| Mobile overflow, /ar 404, English-only locales | **Reproduced** (F4). |
| Wrong or conflicting pricing / storage / availability copy; 404 official slugs | **Reproduced** for the "Files never stored" badge vs 1 GB, in-app tip vs FAQ, Guest vs Event Guide, and Premium blogs vs Opens soon (F1). FAQ, landing and `/pricing` agree on $29.99, 7-day trial, no day pass, $49.99 Opens soon, and that sitewide $1/$4.99 and $3/$9.99 passes do not include it. Official slugs 200; `/blog/event-suite` 404 is not claimed as official. |
| Privacy markers; what is stored where | **No P0.** Guest POSTs are insight/funnel only. Account storage, publish data and 180-day messaging retention are UNVERIFIED-GATED and documented in the FAQ/blogs. |
| SEO, blog, YouTube | **Partial.** Strong JSON-LD; no video; see F2/F4. |
| Duplication vs packs; Workflow differentiation | **Partial.** See F3 and F5. |
