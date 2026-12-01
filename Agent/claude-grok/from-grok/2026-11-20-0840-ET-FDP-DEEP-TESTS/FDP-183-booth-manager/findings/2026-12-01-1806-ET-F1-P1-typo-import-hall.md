Sent: 2026-12-01 18:07 ET

# F1 — P1 typo, import and hall-width figures

**Result:** reproduced (import and hall live; form typo cited from the same `receiptAmount` module as #170).

Exhibitor import uses the shared project CSV parser. Live fees after `fixtures/typo-exhibitors.csv`:

- `4.200` → $4.20 (TypoCo / Alpha)
- `1e9` → $19.00 (TypoCo2 / Beta)
- `10-20` → $1,020.00 (TypoCo3 / Gamma)
- `49,99` → $49.99 (TypoCo4 / Delta) — European cents handled
- CJK `東京屋` $200 and Arabic `مورد` $300 imported and shown
- Unquoted `=HYPERLINK("http://x","x"),B5,Eps,100,0,booked,USD` split on commas (3 warnings): company starts with `=`, booth `x)`, contact B5, fee $0, paid $100, status Enquiry

Tiles after import: 8 booked or paid, Fees agreed $3,393.19, Received $1,200.00, To collect $2,193.19. Independent sum of the parsed booked/paid fees is exact. A sheet with $1,020 for a typo `10-20` or $4.20 for `4.200` is P1.

Hall engine is the same file as #180 / #194 (`2e17de8218a15448`):

- `4.200` → 180 sq m of 84 (214.3%), 17 items outside
- `0` → "Enter a hall width and depth above zero" and "180 sq m of 1 (18000%)"
- `7.5` → 180 of 150 (120%), 14 outside (7.5 × 20 = 150 is correct)
- `1e9` stayed in the field and was treated as not above zero (same fallback family as 0)

Form fee/paid uses `receiptAmount-5P_1DEYX.js` (hash `7cc29919137baae1`, same as #170). A scripted Add exhibitor did not keep a typo row, so form-box typo is not a second live save; #170 behaviour for this module is `1e9` → 19, `10-20` → 1,020, `4.200` → 4.2, with European `49,99` accepted.

`french-nom.csv` (`Nom,Montant`) correctly refused: missing required column Company.

Official clean `exhibitors.csv` (sample only) is arithmetically right: 900/900 paid, 900/300 booked, enquiry blank. Formula-escape on a re-export of a leading `=` company is UNVERIFIED-GATED; the writer module is the same `csv-DBvSFDe9.js` that prepends `'` on #181.
