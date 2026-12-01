Sent: 2026-12-01 05:09 ET

# F9: duplication with C36 and nearby tools; keep or merge 2026-12-01 05:08 ET

| tool | overlap | recommendation |
|---|---|---|
| **Barcode Generator** (200) | Same formats (Code 128, EAN-13, UPC-A, Code 39, ITF-14) as single images; this tool lays them out on label sheets with name and price | **Keep both.** They already link (Next steps). Add "Print on a label sheet" in Barcode Generator that carries the number over |
| **Name Badge Maker** (200, C02/C36) | Badge sheets: this tool has 5392 (4 × 3 in badge inserts) and L7165 "name badges"; Name Badge Maker prints badges from the guest list with QR passes | **Keep, but share one sheet-layout list.** Point "name badges" here to Name Badge Maker when a QR pass is wanted |
| **Guest List & RSVP Tracker** (200) | Feeds names through the shared event project ("Use guest names from my project") | Keep. This is the only data flow, and it explains the event project bar (F7) |
| **Packing Slip Generator** | Shipping paperwork, not labels | Keep. Linked as a next step |
| Certificate, Business Card, Open House Sign-In, Banner, Brochure, Menu, Invitation (C36) | Other print layouts; no label grid | No merge |
| shipping-label, envelope, address-label, sticker, mail-merge, price-tag, QR code, place-card tools | **Don't exist** (404 on the slugs tried) | This tool is the site's only label, address-sheet and price-tag maker. Envelope printing and CSV mail merge are the gaps (F3) |

Conclusion:
- Keep Label Sheet Maker as the label tool.
- Don't add separate shipping/address/price-tag tools; extend this one (CSV import, more templates).
- Share the sheet-layout list with Name Badge Maker.
