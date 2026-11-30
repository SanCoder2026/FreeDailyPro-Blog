Sent: 2026-11-30 09:54 ET

# F7 (P2, live) Uploads, double conversions and the rate limit

Generated 2026-11-30 09:54 ET.

Every conversion is a base64 JSON POST to `/api/trpc/presentation.convert` (disclosed: "Your presentation is sent to our server, converted and deleted right after"). The answer returns the file inline (no stored URL, no Cache-Control header). Uploads per pair (live counts):

| input → target | POSTs | notes |
|---|---|---|
| .pptx → PDF | 1 | PowerPoint to PDF does this in the browser with no upload |
| .pptx → .odp / .ppt | 2 | the converted file is uploaded again to make the PDF preview (.ppt: 529 KB file → 706 KB POST) |
| .ppt/.pps/.pot/.odp/.otp/.key (on drop) | 1 | file is uploaded at drop, before Convert |
| legacy → PDF | 2 | |
| legacy → .odp / .ppt | 3 | odp→odp and ppt→ppt are allowed and go odp→pptx→odp (lossy round trip) while pptx→pptx is refused |

Base64 adds 33%: the 24.1 MB deck sent 33.7 MB (16 s, PDF 6.9 MB). 32.1 MB is refused in the browser with a clear message.

Rate limit: after about 30 POSTs in 5 minutes the server answers 429 "That is a lot of conversions in a short time. Please wait a few minutes and try again." A retry after 4 minutes was still 429. The FAQ says "you may be asked to try again in a few seconds", and "if many people convert at once": it is per client. Because previews add hidden POSTs, a user hits it after ~10–15 conversions.

Server identity in headers: `x-powered-by: Express`, `server: railway-hikari`; PDFs carry `Producer: LibreOffice 25.2.3.2`.

Retention ("deleted right after") cannot be verified from outside: owner question Q2.
