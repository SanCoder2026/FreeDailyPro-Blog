Sent: 2026-12-01 20:17 ET

# F4 — P2 outputs, cap wording, Ctrl+P and charging

**Result:** reproduced.

## Official sample (uncharged Try a sample)

Tiles: 2 booked or paid, Fees agreed $1,800.00, Received $1,200.00, To collect $600.00 (Northwind A1 paid 900/900, Contoso A2 booked 900/300, Fabrikam enquiry). Copy and CSV agree exactly.

- Copy (148 characters, 20:09 EST): remain **10→10**. Text: “Sample offsite: exhibitors / Enquiries: 1, booked: 1, paid: 1, cancelled: 0 / Booth fees agreed: $1,800.00 / Received: $1,200.00 / Still to collect: $600.00.”
- `exhibitors.csv` (277 B, 20:09:13 EST): remain **10→9**. UTF-8 BOM, CRLF. Columns ID, Company, Booth, Contact, Email, Phone, Status, Fee, Paid, Currency, Needs, Notes. Three rows; “Power, wifi” quoted. Independent sums match the tiles.
- Rapid same-file CSV after that first charge: 12 further clicks about 180–198 ms apart, remain stayed at 9 (**13 clicks, 1 charge** including the official file).
- Second Copy at 9 remaining: still unmetered (9→9).
- Blank CSV (`exhibitors-template.csv`, 78 B, header only, BOM + CRLF): **9→8**.
- Save project (`Sample-offsite.fdp-project.json`, 9,909 B): **8→7**. The file includes a pass key (redacted in this pack) and the guest-pass warning is on the page.

There is no official PDF or PNG on this tool.

## Cap at 0

Copy, Download CSV and Save project all open the dialog. Title: “Today's trial uses are done” (CSV click used the sibling heading “You've used today's trial uses”). Body: today’s 10 trial uses are shared by all Professional Tools; Monthly **$4.99** or Day Pass **$1**; “Either pass removes the “Created with FreeDailyPro.com” mark from your **PDFs and images**.” That generic mark sentence does not apply to Copy, CSV or a project file. Not now / Close. Toast: downloading / generating was not done; uses start again at midnight UTC. Workflow products are not included. Quick Buy stayed on the page. Stopped; no card.

## Ctrl+P at 0

CDP Letter print, **2 pages**, 311,865 B, 20:14:14 EST, Chromium/Skia. **No** “Created with FreeDailyPro.com” mark. Page 1 has site chrome (breadcrumb, Quick Buy, “Ads-free unlimited usage”, 0 remaining, cap toast) and the sample list with **$1,800.00 / $1,200.00 / $600.00**, Northwind / Priya Nair and Contoso / Daniel Cho. Page 2 has the project bar and the pass-key warning, not a blank shield (brightness ~212, with text).
