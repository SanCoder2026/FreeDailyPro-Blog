Sent: 2026-12-01 06:47 ET

# F4 (P3): LinkedIn/X link handling · 2026-12-01 06:47 ET

| typed | link | mode |
|---|---|---|
| linkedin.com/company/acme-traders | `https://www.linkedin.com/in/company/acme-traders` (broken) | S |
| asha-rao | `https://www.linkedin.com/in/asha-rao` ✔ | S |
| full URL on evil.example in the LinkedIn field | `https://evil.example/…` labelled "LinkedIn" | S |
| @markerx | `https://x.com/markerx` ✔ | R |

**Fix:** keep a full linkedin.com URL as typed (company, school, showcase pages); warn when the host is not linkedin.com / x.com / twitter.com.
