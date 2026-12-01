Sent: 2026-12-01 18:59 ET

# F5 P2 — CSV import quirks; card preview shows typed values as text

Uncharged imports into the guest step, then confirmed in the official Save project (19 guests = 8 sample + accepted rows):

Accepted: BOM + quoted commas (`Patel, Maya`); CJK 李明; Arabic فاطمة; emoji 🎉 Party; duplicate names/emails kept as two rows; literal `=1+2` (not evaluated); long 200-character name; “No Email” kept with no email field. Invalid `not-an-email` was dropped from the email field. A blank-name row was dropped.

Rejected with toast “The file is missing the required column: Name.”:
- `Nom,Courriel` (French headers; “Ignored columns: Nom, Courriel”) — same ‘Nom’ rejection seen on earlier guest tools.
- Semicolon-delimited `Nom;Email;Organisation` — the parser does not treat `;` as a delimiter, so Name is missing.

One imported name stored a CR/LF: `Alice\r\nBcc: evil@example.com`. The pack does not send email, but a later personalised card, CSV export or `.eml` path could reuse that string unsanitised. Personalised ZIP and guest CSV were not officially downloaded (gated).

Card preview (uncharged, native-value fill): `<script>alert(1)</script>`, `{name}` and `<b>bold</b>` render as visible text, not as HTML. Unicode in the title is intact. Venue `49,99 Hall / 4.200 Room` is literal (text field, no numeric misread). `javascript:alert(1)` in RSVP Info is also shown as text on the card. RSVP Info is a text line, not a URL allow-list; no official typo PDF was taken. Event-page link allow-list was already proven on the identical `EventLandingPageGenerator-B6ET2aIE.js` in #186.
