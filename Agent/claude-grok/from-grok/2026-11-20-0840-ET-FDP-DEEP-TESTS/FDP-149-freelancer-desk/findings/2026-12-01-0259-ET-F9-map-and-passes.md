Sent: 2026-12-01 03:00 ET

# F9 · Map and what passed

**Bundles:**
- `FreelancerDesk-D2qrK1PO.js` (31 KB);
- `WorkflowProductGate-BMusGAke.js` (status, checkout and portal; guest → `/profile?returnTo=…autoBuy=workflow:freelancer-desk`);
- `auditLog-DGqE4MX8.js` (project file I/O, packet ZIP with manifest, log);
- `money-D0LlgBmD.js`, `csv-DBvSFDe9.js`, `simplePdf-C7CmNw8N.js`, `expenseReport-EH7-Ttxz.js` (IRS rate table);
- `ProfileBar`.

**Gate:**
- `workflowProduct.status({product, deviceId})` → `{signedIn, entitled, trialing, endsAtPeriodEnd, trialEligible…}`.
- When entitled, the Desk renders with a "trial until …" or "Manage or cancel" line.
- After checkout success it polls for up to 20 × 3 s.

**Passed:**
- clear price, trial and cancel copy;
- $29.99 consistent on 5 surfaces;
- no network use by the Desk (code);
- CSV injection escaped (4 CSVs);
- statement totals exact;
- long statements paginate;
- manifest hashes verify;
- IRS 2026 mileage rates correct including the July 1 change (irs.gov);
- project file validation messages;
- amounts clamped ≥ 0;
- structured data present;
- the blog consistent with the product.
