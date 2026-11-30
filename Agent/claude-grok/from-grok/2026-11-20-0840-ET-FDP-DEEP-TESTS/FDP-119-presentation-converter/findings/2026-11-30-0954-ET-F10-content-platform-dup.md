Sent: 2026-11-30 09:54 ET

# F10 (P2) Content, platforms, locales, duplication

Generated 2026-11-30 09:54 ET.

- No blog post: /blog/presentation-converter → "Post Not Found". No YouTube video (0 of 991 channel titles mention it). og:image is the site default.
- FAQ errors: Keynote "convert it to .pptx or PDF" (odp/ppt also work); rate limit "few seconds" (F7); FAQ lists .pps but not .ppsx/.potx/.pptm/.otp that the picker accepts (F4).
- Locales: /es /hi /de /ja load with html lang set but English title/H1/content; /ar → 404 (not in hreflang, consistent). /de shows only the $3/$9.99 Premium prices (no $1/$4.99 strip). /ja desktop overflows horizontally. iPhone SE: 329 px content in 320 px (a button). Target buttons 32 px high on phones (<44).
- axe: desktop label-content-name-mismatch (1, serious), region (1); Pixel 7 colour-contrast on the "Advertisement" labels under filled ad slots (fix the label colour in the reserved slot; do not remove ads).
- Share: "Link copied to clipboard" with the clean tool URL. Open from Google Drive → Google sign-in (not continued). Save to Google Drive / Save to my cloud storage at 0 uses → pass dialog / "Cloud storage $4.99, sign in first" (no upload). Quick Buy: Day pass → email prompt; Monthly → Stripe checkout (stopped).
- Duplication: PowerPoint to PDF (in-browser for .pptx, raster, no upload, badged) vs this tool's .pptx→PDF (server, vector text, metadata). Universal File Converter (Premium, 2 trial uses) runs the same server conversions. File Conversion Studio's badge says "Runs on your device" while its own text says presentations go to the server. Suggest: keep Presentation Converter as the one format hub, send .pptx→PDF to PowerPoint to PDF (or run it in-browser here), and have the others call this tool's flow.
