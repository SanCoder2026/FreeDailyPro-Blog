Sent: 2026-12-01 01:43 ET

# F4 · P3 · Output and messages — 2026-12-01 01:42 ET

- **Long party names** are not wrapped: S12's 90-character buyer name runs past the right margin (analysis/render/S12-1).
- **Ship-to** repeats the buyer name; this is fine, but there is no separate ship-to contact field.
- **Non-Latin text** (Arabic, Chinese, emoji) is drawn as images. It renders correctly (S11, 16 images) but is not searchable or copyable. Helvetica isn't embedded (standard font).
- **File name** = the PO number only (`PO-2026-0099.pdf`; "PO/2026:01*?" → "PO-2026-01.pdf", by code). The blog suggests number + supplier.
- **Error copy:** "Please fill in your name or company in the first box." / "…the other party's name in the second box." The boxes are labelled Buyer name and Vendor name.
- **Silent drop:** S9's second line (qty 3, $99, no description) is left out of the total and the PDF with no message. An order with only that line gets "Add at least one line with a description."
- Not verified (pool): the "Created with FreeDailyPro.com" line on a real trial PDF.
