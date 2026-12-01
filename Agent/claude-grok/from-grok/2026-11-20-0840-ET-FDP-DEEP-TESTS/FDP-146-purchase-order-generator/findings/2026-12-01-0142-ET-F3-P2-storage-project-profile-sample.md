Sent: 2026-12-01 01:43 ET

# F3 · P2 · Storage, project bar, profile and sample — 2026-12-01 01:42 ET

- **Reload clears the form:** buyer, vendor and lines were empty after reload (side.json afterReload). The profile (`fdp-business-profile-v1`) and project (`fdp-project-v1`) stay in sessionStorage.
- **"Try a sample" is an event sample:** it loads "Project: Sample offsite" with vendors Harbour Hotel, Greenleaf Catering and ClearView AV, plus "Start from an accepted quote". The PO form itself is not filled.
- **Project bar copy:** "Project: My event" and the guest-pass warning ("The saved file includes a pass key: the secret that signs the QR codes on guest passes…") appear on the PO page.
- **Ledger:** "Add to project ledger as a cost" adds the same PO each time it's pressed (two identical toasts, no duplicate warning). It is not charged. The toast points to "the Expense Tracker" (/tool/expense-tracker, 200).
- **Profile:**
  - The crafted profile fills buyer name, address, tax ID, EUR, tax 19, label VAT, A4 and number PO-0042 (from `numbering.purchaseOrder` PO-0041).
  - Its `defaults.terms` "Net 45" is **not** applied (Payment terms stays empty).
  - The logo prints (S20), but there is no way to add a logo on this page: there is no image input, only a profile file made elsewhere.
- **Auto-numbering (code):** after a successful download the profile's PO number is stored (`Ae(...)`), so the next PO is +1. This happens only with a loaded profile; otherwise the number stays PO-001 every time. Not verifiable live (pool refused); see the rerun row.

**Fix:**
- Keep the form in the tab like the project, or say it is not kept.
- A PO sample.
- PO wording in the project bar and no pass-key text here.
- A duplicate warning on the ledger.
- Apply the profile's terms.
- Either a logo input or a note "add a logo in your business profile".
