Sent: 2026-12-01 02:21 ET

# F3 · P2 · Quote-specific gaps — 2026-12-01 02:20 ET

- **Validity:**
  - "Valid until" is set once to quote date + 30 (01 Dec → 31 Dec) and does not follow later Date changes. V3: Date 2027-03-01 leaves Valid until 2026-12-31 → warning "…would already be expired".
  - V2: a quote dated 5 Jan 2026 and valid until 4 Feb 2026 (both before today) gets no warning.
  - V1 (expiry before issue) is warned, not blocked.
  - Clearing Valid until is allowed (the note shows "Valid until starts at 30 days…"); the PDF for an empty validity was not built.
- **Accept block:** "Accepted by: ____" and "Date: ____" only. With long terms it lands alone on the next page (S12 p.2), away from the total.
- **Line items:**
  - A negative line (credit or discount) is blocked ("Line 1 has a negative price. Prices must be 0 or more."); the discount is one % on the subtotal.
  - There is no per-line discount or tax.
  - A 0-price "optional" line prints $0.00 and can't be marked optional.
- **Deposit / payment schedule:** plain text in "Terms and notes" only; not calculated or shown in the totals.
- **Quote → invoice:**
  - The "NEXT STEP" card says "Once the quote is accepted, turn it into an invoice with payment terms and a deposit." "Open Invoice Generator" opens an empty Invoice Generator: no parties or lines carried (msg.json).
  - Invoice Generator does not mention or link to quotes.
  - The page FAQ and Tips say "Use the same lines", i.e. retype.
- **Blog contradiction:** /blog/build-client-proposal-pdf-outline says "Quote Generator is a Professional Tool with 10 trial uses a day". The tool page says Premium Application, 2 trial uses a day.
