Sent: 2026-12-01 03:41 ET

# F6 · P2 · Report PDF layout

**Evidence:** sim PDFs R1, S50 (6 pp), S200 (18 pp), EDGE; images in `evidence/results/sim-*/blobs/`.

- **Mileage Date column too narrow:** every trip date breaks over two lines ("2026-11-0" / "4"). It happens in every PDF, real ones included (`live/charge/real-expense-report.pdf`).
- **Large amounts break:** "$99,999,999,99" / "9.00" in the Amount cell and the total.
- **Headers are not repeated** on continuation pages. S50 page 2 starts straight into the expense rows; S200 has 18 pages with one header per table.
- **Orphaned heading:** in R1, "Summary / Amount" sits at the foot of page 1 and the rows are on page 2.
- **Mileage table "Total" mixes types:** it adds medical and charity (R1: 109.6 mi / $73.18), while the reimbursed "Business mileage" is 92.6 mi / $69.66. The note under the table explains this, but the bold total reads like the claim.

**Passed:**
- no lost rows (50/50, 200/200);
- Total expenses and the Summary at the end;
- the signature block present;
- long words wrap inside the cell;
- "Page x of y" footer;
- the mark line in real downloads only.
